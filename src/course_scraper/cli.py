import json
import logging
from pathlib import Path
from typing import Annotated

import typer

from course_scraper.core import Scraper

logger = logging.getLogger(__name__)

app = typer.Typer()

Year = Annotated[str | None, typer.Option("--year")]
Out = Annotated[Path, typer.Option("--out", "-o")]
Verbose = Annotated[bool, typer.Option("--verbose", "-v")]


def _setup_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.INFO if verbose else logging.WARNING,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def _write(data: list[dict], out: Path, name: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    output_file = out / f"{name}.json"
    with open(output_file, "w") as file:
        json.dump(data, file)

    logger.info(f"{len(data)} {name} written to {output_file}")


@app.command()
def courses(year: Year = None, out: Out = Path("data"), verbose: Verbose = False) -> None:
    _setup_logging(verbose)
    data = Scraper(year).courses()
    if not data:
        raise typer.Exit(1)
    _write(data, out, "courses")


@app.command()
def programs(year: Year = None, out: Out = Path("data"), verbose: Verbose = False) -> None:
    _setup_logging(verbose)
    data = Scraper(year).programs()
    if not data:
        raise typer.Exit(1)
    _write(data, out, "programs")


def main() -> None:
    app()
