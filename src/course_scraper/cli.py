import json
import logging
from pathlib import Path
from typing import Annotated

import typer

from course_scraper.core import courses, programs

logger = logging.getLogger(__name__)

app = typer.Typer()

Year = Annotated[str | None, typer.Option("--year")]
Out = Annotated[Path, typer.Option("--out", "-o")]
Verbose = Annotated[bool, typer.Option("--verbose", "-v")]


def setup_logging(verbose: bool) -> None:
    logging.basicConfig(
        level=logging.INFO if verbose else logging.WARNING,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def write_file(data: list[dict], out: Path, name: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    output_file = out / f"{name}.json"
    with open(output_file, "w") as file:
        json.dump(data, file)

    logger.info(f"{len(data)} {name} written to {output_file}")


@app.command()
def courses(year: Year = None, out: Out = Path("data"), verbose: Verbose = False) -> None:
    setup_logging(verbose)
    data = courses(year)
    if not data:
        raise typer.Exit(1)
    write_file(data, out, "courses")


@app.command()
def programs(year: Year = None, out: Out = Path("data"), verbose: Verbose = False) -> None:
    setup_logging(verbose)
    data = programs(year)
    if not data:
        raise typer.Exit(1)
    write_file(data, out, "programs")


def main() -> None:
    app()
