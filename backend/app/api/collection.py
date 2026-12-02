from fastapi import APIRouter, UploadFile, File, Depends
from app.schema import UploadResponse, CollectionResponse, CreateCollectionRequest
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.pipeline import Pipeline
from app.db.model import Collection, Document

router = APIRouter(prefix="/collection", tags=["collection"])

pipelines = dict()


@router.get("/all")
async def get_collections(
    user_id: int, db: Session = Depends(get_db)
) -> list[CollectionResponse]:
    collections = db.query(Collection).filter(Collection.user_id == user_id).all()
    return [
        CollectionResponse(
            id=collection.id,
            collection_name=collection.collection_name,
            user_id=collection.user_id,
        )
        for collection in collections
    ]


@router.get("/{collection_id}")
async def get_collection(
    user_id: int, collection_id: int, db: Session = Depends(get_db)
):
    collection = (
        db.query(Collection)
        .filter(Collection.id == collection_id, Collection.user_id == user_id)
        .first()
    )
    pipeline = Pipeline(str(collection_id))
    pipelines[str(collection_id)] = pipeline
    return CollectionResponse(
        id=collection.id,
        collection_name=collection.collection_name,
        user_id=collection.user_id,
    )


@router.post("/create")
async def create_collection(
    request: CreateCollectionRequest, db: Session = Depends(get_db)
):
    collection_name = request.collection_name
    user_id = request.user_id
    collection = Collection(collection_name=collection_name, user_id=user_id)
    db.add(collection)
    db.commit()
    db.refresh(collection)
    pipeline = Pipeline(str(collection.id))
    pipelines[str(collection.id)] = pipeline
    return CollectionResponse(
        id=collection.id,
        collection_name=collection.collection_name,
        user_id=collection.user_id,
    )


@router.post("/{collection_id}/upload", response_model=UploadResponse)
async def upload(
    collection_id: int,
    db: Session = Depends(get_db),
    files: list[UploadFile] = File(...),
) -> UploadResponse:
    filenames = []
    contents = []
    pipeline = pipelines[str(collection_id)]
    for file in files:
        filename = file.filename
        try:
            content = await file.read()
            if not content:
                return UploadResponse(
                    filename=filename, message="Uploaded file is empty"
                )
            filenames.append(filename)
            contents.append(content)
            doc = Document(filename=filename, collection_id=int(collection_id))
            db.add(doc)
            db.commit()
        except Exception as e:
            print(f"Upload error: {e}")
            return UploadResponse(
                filename=filename, message="Error occurred while uploading file"
            )
        finally:
            await file.close()
    try:
        pipeline.add_document(contents, filenames)
        return UploadResponse(filename="", message="Upload Successful")
    except:
        return UploadResponse(
            filename="", message="Error occurred while uploading file"
        )
