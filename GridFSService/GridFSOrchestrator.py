from fastapi import APIRouter, UploadFile, File, HTTPException
from GridFSStorage import save_files_to_mongo

router = APIRouter()


@router.post("/upload/")
def save_bynery_to_mongo(file: UploadFile = File(...)):

    try:

        image_in_bucket = save_files_to_mongo(file=file)

        return {
            "status": "secsess",
            "message": f"file {image_in_bucket['image_name']} posted to mongodb ",
            "file id": {image_in_bucket["image_id_mongo"]},
        }

    except Exception as e:
        raise HTTPException(
            status_code=402,
            detail=f"Error posting image: {file.filename} to mongo , Error:{str(e)}",
        )

