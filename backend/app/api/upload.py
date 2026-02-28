import uuid
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

router = APIRouter(tags=["upload"])

# Directory for uploaded files (relative to backend root when running uvicorn from backend)
UPLOAD_DIR = Path(__file__).resolve().parent.parent.parent / "static" / "uploads"
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"}
ALLOWED_VIDEO_EXTENSIONS = {".mp4", ".webm"}


def _ensure_upload_dir():
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/upload/image")
def upload_image(file: UploadFile = File(...)):
    """Accept an image file, store it under static/uploads, return the URL path to the file."""
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Allowed image types: {', '.join(ALLOWED_EXTENSIONS)}",
        )
    _ensure_upload_dir()
    unique_name = f"{uuid.uuid4().hex}{suffix}"
    path = UPLOAD_DIR / unique_name
    try:
        contents = file.file.read()
        path.write_bytes(contents)
    finally:
        file.file.close()
    url = f"/static/uploads/{unique_name}"
    return {"url": url}


@router.post("/upload/video")
def upload_video(file: UploadFile = File(...)):
    """Accept a short video file, store it under static/uploads, return the URL path to the file."""
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_VIDEO_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Allowed video types: {', '.join(ALLOWED_VIDEO_EXTENSIONS)}",
        )
    _ensure_upload_dir()
    unique_name = f"{uuid.uuid4().hex}{suffix}"
    path = UPLOAD_DIR / unique_name
    try:
        contents = file.file.read()
        path.write_bytes(contents)
    finally:
        file.file.close()
    url = f"/static/uploads/{unique_name}"
    return {"url": url}
