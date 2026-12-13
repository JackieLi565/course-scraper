# Course Scraper

A simple web scraping project that extracts, transforms, and loads (ETL) courses and programs from [Toronto Metropolitan University's](https://www.torontomu.ca/calendar/) undergraduate course calendar.

## Getting started

**Requirements**: Python 3.10+ and [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

### Usage

Each command scrapes a different part of the undergraduate calendar and writes the results as JSON to the output directory (`data/` by default).

```bash
# Scrape all undergrad programs -> data/programs.json
uv run course-scraper programs

# Scrape all undergrad courses -> data/courses.json
uv run course-scraper courses
```

| Flag              | Description                                                                                                                                  | Default |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ------- |
| `--year`          | Academic year of the calendar to scrape. Defaults to the current academic year, which runs from September 1 to August 31 (e.g. `2026-2027`). | current |
| `--out`, `-o`     | Directory the JSON file is written to.                                                                                                       | `data/` |
| `--verbose`, `-v` | Log progress (`INFO`) instead of only warnings.                                                                                              | off     |

```bash
uv run course-scraper courses --year 2022-2023 -o out -v
```

There is no guarantee that future and calendars prior to 2016-2017 can be successfully scrapped.

### Use as a library

```bash
uv add git+https://github.com/JackieLi565/course-scraper@v0.1.0
```

```python
from course_scraper import Scraper

scraper = Scraper(year="2022-2023")
programs = scraper.programs()
courses = scraper.courses()
```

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
