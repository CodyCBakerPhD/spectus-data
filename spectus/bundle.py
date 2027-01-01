"""
What the web page reads: the records of the `data` branch joined into few files, for the `viewer` branch.

The page, https://github.com/con/spectus, is a static site that reads these files straight from GitHub. One file per
owner and month, `{owner}/{YYYYMM}.jsonl`, keeps it to a few requests however many repositories there are, and
`manifest.json` beside them says which there are. Everything here can be made again from the `data` branch.
"""

import datetime
import functools
import json
import pathlib
import re
import shutil
import typing

import jsonschema

from . import records
from .storage import DataStore

MANIFEST_SCHEMA_PATH = records.SCHEMAS_DIRECTORY / "manifest.schema.json"
# To be raised when the page has to be changed before it can read what is written here
FORMAT = 1

_MONTH_FILE = re.compile(r"\d{6}\.jsonl")


@functools.cache
def _validator() -> jsonschema.Draft201909Validator:
    schema = json.loads(MANIFEST_SCHEMA_PATH.read_text())
    return jsonschema.Draft201909Validator(schema, format_checker=jsonschema.Draft201909Validator.FORMAT_CHECKER)


def _clear(directory: pathlib.Path, /) -> None:
    """Empty a directory, but for the `.git` of a checkout."""
    for path in directory.iterdir():
        if path.name == ".git":
            continue
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()


def write_bundle(*, data_dir: pathlib.Path, output_dir: pathlib.Path, now: datetime.datetime) -> dict[str, typing.Any]:
    """
    Write the bundle of the records in a checkout of the `data` branch, in place of whatever is in `output_dir`.

    Returns
    -------
    dict
        The manifest.

    """
    store = DataStore(data_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    _clear(output_dir)

    repositories: dict[str, list[str]] = {}
    for repository in store.repositories():
        for path in sorted((store.directory / repository).iterdir()):
            if not _MONTH_FILE.fullmatch(path.name):
                continue
            repositories.setdefault(repository, []).append(path.stem)
            joined_path = output_dir / repository.partition("/")[0] / path.name
            joined_path.parent.mkdir(exist_ok=True)
            with path.open() as file, joined_path.open("a") as joined:
                # A record keeps the name its repository had before it was renamed; it is filed under the one it has now
                joined.writelines(
                    records.to_line(records.from_line(line) | {"repository": repository}) + "\n"
                    for line in file
                    if line.strip()
                )

    manifest = {"format": FORMAT, "generated_at": records.format_datetime(now), "repositories": repositories}
    _validator().validate(manifest)
    (output_dir / "manifest.json").write_text(json.dumps(manifest, indent=4) + "\n")
    return manifest
