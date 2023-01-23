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
programs_url = url + f"/calendar/{YEAR}/programs/"

res = requests.get(programs_url)
if res.status_code != 200:
    exit(f"Request to {programs_url} failed")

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
            "year": YEAR,
            "program": a_tag.text.strip(),
            "url": url + a_tag.get("href").strip(),
            "faculty": tds[0].text.strip(),
        }
    )

output_file = OUTPUT_DIR / "programs.json"
with open(output_file, "w") as file:
    json.dump(programs, file)

logger.info(f"programs written to {output_file}")
