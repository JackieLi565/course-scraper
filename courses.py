import json
import requests
import logging
from pathlib import Path
from bs4 import BeautifulSoup

YEAR = "2022-2023"
OUTPUT_DIR = Path(__file__).parent / "data"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


url = "https://www.torontomu.ca"
courses_url = url + f"/calendar/{YEAR}/courses/"

res = requests.get(courses_url)
if res.status_code != 200:
    exit(f"Request to {courses_url} failed")

soup = BeautifulSoup(res.content, "html.parser")

# extract each course group from the table excluding the header
table_rows = soup.find_all("tr")[1::]

courses = []

# iterate through each course group
json_endpoint = "/jcr:content/content/rescalendarcoursestack.data.1.json"
for row in table_rows:
    tds = row.find_all("td")
    a_tag = tds[0].find("a")

    course_category = str(a_tag.text).split("(")[0].strip()
    category_endpoint = a_tag.get("href").split(".html")[0] + json_endpoint

    res = requests.get(url + category_endpoint)
    if res.status_code != 200:
        logger.warning(f"request to category {category_endpoint} failed with code {res.status_code}")

    payload = res.json()

    # Iterate through each course and request the detail payload
    for course in payload["data"]:
        course_endpoint = course["dataURL"]
        res = requests.get(url + course_endpoint)
        if res.status_code != 200:
            logger.warning(f"request to course {course_endpoint} failed with code {res.status_code}")

        payload: dict = res.json()
        courses.append(
            {
                "year": YEAR,
                "category": course_category,
                "title": payload["longTitle"],
                "description": str(payload["courseDescription"])
                .encode("utf-8")
                .decode("unicode_escape"),
                "url": url + course["page"],
                "course": payload["courseCode"],
                "alpha": payload.get("courseAlphaCode", None),
                "code": payload.get("courseNumberCode", None),
                "antirequisites": payload.get("antirequisites", None),
                "prerequisites": payload.get("prerequisites", None),
                "customrequisites": payload.get("customrequisites", None),
                "corequisites": payload.get("corequisites", None),
            }
        )

    logger.info(f"category {course_category} requests complete")

output_file = OUTPUT_DIR / "courses.json"
with open(output_file, "w") as file:
    json.dump(courses, file)

logger.info(f"courses written to {output_file}")
