import logging
from datetime import date

import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)

BASE_URL = "https://www.torontomu.ca"

class Scraper:
    def __init__(self, year: str | None = None):
        self.year = year or self.academic_year()
        self.courses_url = BASE_URL + f"/calendar/{self.year}/courses/"
        self.programs_url = BASE_URL + f"/calendar/{self.year}/programs/"

    @staticmethod
    def academic_year(today: date | None = None) -> str:
        today = today or date.today()
        start = today.year if today.month >= 9 else today.year - 1
        return f"{start}-{start + 1}"

    def courses(self) -> list[dict]:

        res = requests.get(self.courses_url)
        if res.status_code != 200:
            logger.error(f"request to {self.courses_url} failed with code {res.status_code}")
            return []

        soup = BeautifulSoup(res.content, "html.parser")

        # extract each course group from the table excluding the header
        table_rows = soup.find_all("tr")[1::]

        courses = []

        # iterate through each course group
        json_endpoint = "/jcr:content/content/rescalendarcoursestack.data.1.json"
        for i, row in enumerate(table_rows, start=1):
            tds = row.find_all("td")
            a_tag = tds[0].find("a")

            course_category = str(a_tag.text).split("(")[0].strip()
            category_endpoint = a_tag.get("href").split(".html")[0] + json_endpoint

            res = requests.get(BASE_URL + category_endpoint)
            if res.status_code != 200:
                logger.warning(f"request to category {category_endpoint} failed with code {res.status_code}")
                continue

            payload = res.json()

            # Iterate through each course and request the detail payload
            for course in payload["data"]:
                course_endpoint = course["dataURL"]
                res = requests.get(BASE_URL + course_endpoint)
                if res.status_code != 200:
                    logger.warning(f"request to course {course_endpoint} failed with code {res.status_code}")
                    continue

                payload: dict = res.json()
                courses.append(
                    {
                        "year": self.year,
                        "category": course_category,
                        "title": payload["longTitle"],
                        "description": str(payload["courseDescription"])
                        .encode("utf-8")
                        .decode("unicode_escape"),
                        "url": BASE_URL + course["page"],
                        "course": payload["courseCode"],
                        "alpha": payload.get("courseAlphaCode", None),
                        "code": payload.get("courseNumberCode", None),
                        "antirequisites": payload.get("antirequisites", None),
                        "prerequisites": payload.get("prerequisites", None),
                        "customrequisites": payload.get("customrequisites", None),
                        "corequisites": payload.get("corequisites", None),
                    }
                )

            logger.info(f"{course_category.lower()} category completed ({i}/{len(table_rows)})")

        return courses

    def programs(self) -> list[dict]:
        res = requests.get(self.programs_url)
        if res.status_code != 200:
            logger.error(f"request to {self.programs_url} failed with code {res.status_code}")
            return []

        soup = BeautifulSoup(res.content, "html.parser")

        # extract each program from the table excluding the header
        table_rows = soup.find_all("tr")[1::]

        programs = []

        # iterate through each program
        for row in table_rows:
            tds = row.find_all("td")
            a_tag = tds[1].find("a")

            programs.append(
                {
                    "year": self.year,
                    "program": a_tag.text.strip(),
                    "url": BASE_URL + a_tag.get("href").strip(),
                    "faculty": tds[0].text.strip(),
                }
            )

        return programs
