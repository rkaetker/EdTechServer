from flask import Blueprint, abort, current_app, render_template, send_file

from .repository import WorksheetNotFound
from .service import WorksheetService

worksheets = Blueprint("worksheets", __name__)


def _service() -> WorksheetService:
    return current_app.extensions["worksheet_service"]


@worksheets.get("/courses/<course_id>/worksheets/<worksheet_id>")
def show_worksheet(course_id: str, worksheet_id: str):
    try:
        worksheet = _service().get_worksheet(course_id, worksheet_id)
    except WorksheetNotFound:
        abort(404)

    return render_template(
        "worksheets/master.html",
        worksheet=worksheet,
        course_id=course_id,
        worksheet_mode=True,
        element_types={element["type"] for element in worksheet["elements"]},
    )


@worksheets.get("/courses/<course_id>/worksheets/images/<path:filename>")
def worksheet_image(course_id: str, filename: str):
    try:
        image_path = _service().get_image_path(course_id, filename)
    except WorksheetNotFound:
        abort(404)
    return send_file(image_path)
