from typing import Any

from pathlib import Path

from .repository import WorksheetRepository


class WorksheetService:
    _element_types = {"gallery", "instructions", "multiple-choice", "table"}

    def __init__(self, repository: WorksheetRepository):
        self.repository = repository

    def get_worksheet(self, course_id: str, worksheet_id: str) -> dict[str, Any]:
        worksheet = self.repository.get_worksheet(course_id, worksheet_id)
        elements = worksheet.get("elements")
        if not isinstance(elements, list):
            raise ValueError(
                f"Worksheet '{course_id}/{worksheet_id}' must have an elements list"
            )
        for element in elements:
            if (
                not isinstance(element, dict)
                or element.get("type") not in self._element_types
            ):
                raise ValueError(
                    f"Worksheet '{course_id}/{worksheet_id}' contains an "
                    "invalid or unsupported element"
                )
        return worksheet

    def get_image_path(self, course_id: str, filename: str) -> Path:
        return self.repository.get_image_path(course_id, filename)
