# Course Scraper

A simple web scraping project that extracts, transforms, and loads (ETL) courses and programs from [Toronto Metropolitan University's](https://www.torontomu.ca/calendar/) undergraduate course calendar.

## Getting started

**Requirements**: Python 3.9+ and a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### Usage

Each script scrapes a different part of the undergraduate calendar and writes the results to the `data/` directory.

```bash
# Scrape all undergrad programs -> data/programs.json
python programs.py

# Scrape all undergrad courses -> data/courses.json
python courses.py
```

## Calendar configuration

Both scripts target the latest calendar by default. To scrape a different academic year, change the `YEAR` constant.

```python
YEAR = "2022-2023"
```

There is no guarantee that future and calendars prior to 2016-2017 can be successfully scrapped.

## Schema

### Programs

`data/programs.json` contains a list of program objects.

| Field     | Type     | Description                                                 | Example                                                                                              |
| --------- | -------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `year`    | `string` | Academic year of the calendar the program was scraped from. | `"2022-2023"`                                                                                        |
| `program` | `string` | Name of the program.                                        | `"Arts and Contemporary Studies"`                                                                    |
| `url`     | `string` | Link to the program's calendar page.                        | `"https://www.torontomu.ca/content/ryerson/calendar/2022-2023/programs/arts/arts_contemporary.html"` |
| `faculty` | `string` | Faculty that offers the program.                            | `"Faculty of Arts"`                                                                                  |

### Courses

`data/courses.json` contains a list of course objects.

| Field              | Type             | Description                                                   | Example                                                                                    |
| ------------------ | ---------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `year`             | `string`         | Academic year of the calendar the course was scraped from.    | `"2022-2023"`                                                                              |
| `category`         | `string`         | Course category the course is listed under.                   | `"Accounting"`                                                                             |
| `title`            | `string`         | Full course title.                                            | `"Introductory Financial Accounting"`                                                      |
| `description`      | `string`         | Course description.                                           | `"The course is designed to give students..."`                                             |
| `url`              | `string`         | Link to course calendar page.                                 | `"https://www.torontomu.ca/content/ryerson/calendar/2022-2023/courses/accounting/ACC/100"` |
| `course`           | `string`         | Full course code.                                             | `"ACC 100"`                                                                                |
| `alpha`            | `string \| null` | Alpha code.                                                   | `"ACC"`                                                                                    |
| `code`             | `string \| null` | Numeric code.                                                 | `"100"`                                                                                    |
| `antirequisites`   | `string \| null` | Courses that can't be taken for credit alongside this course. | `"ACC 110 and AFA 100"`                                                                    |
| `prerequisites`    | `string \| null` | Courses that must be completed before taking this course.     | `"ACC 100 and ACC 406"`                                                                    |
| `customrequisites` | `string \| null` | Other enrollment requirements or restrictions.                | `"Not available to Ted Rogers School of Management students."`                             |
| `corequisites`     | `string \| null` | Courses that must be taken at the same time as this course.   | `"ACC 514"`                                                                                |
