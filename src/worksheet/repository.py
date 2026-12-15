import json
import re
from pathlib import Path
from typing import Any


class WorksheetNotFound(LookupError):
    pass


class WorksheetRepository:
    _identifier = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")

    def __init__(self, data_dir: Path):
        self.data_dir = data_dir

    def get_worksheet(self, course_id: str, worksheet_id: str) -> dict[str, Any]:
        if not self._identifier.fullmatch(course_id):
            raise WorksheetNotFound(f"Invalid course identifier: {course_id}")
        if not self._identifier.fullmatch(worksheet_id):
            raise WorksheetNotFound(
                f"Invalid worksheet identifier: {worksheet_id}"
            )

        file_path = (
            self.data_dir
            / "courses"
            / course_id
            / "worksheets"
            / f"{worksheet_id}.json"
        )
        try:
            with file_path.open(encoding="utf-8") as worksheet_file:
                worksheet = json.load(worksheet_file)
        except FileNotFoundError as error:
            raise WorksheetNotFound(
                f"Worksheet not found: {file_path}"
            ) from error

        if not isinstance(worksheet, dict):
            raise ValueError(f"Expected a JSON object in {file_path}")
        return worksheet

    def get_image_path(self, course_id: str, filename: str) -> Path:
        if not self._identifier.fullmatch(course_id):
            raise WorksheetNotFound(f"Invalid course identifier: {course_id}")

        image_dir = (self.data_dir / "courses" / course_id / "images").resolve()
        image_path = (image_dir / filename).resolve()
        try:
            image_path.relative_to(image_dir)
        except ValueError as error:
            raise WorksheetNotFound("Invalid worksheet image path") from error
        if not image_path.is_file():
            raise WorksheetNotFound(f"Worksheet image not found: {filename}")
        return image_path
