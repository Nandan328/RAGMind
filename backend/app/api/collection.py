from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, status
from app.schema import UploadResponse, CollectionResponse, CreateCollectionRequest, User
from app.db.session import get_db
from sqlalchemy.orm import Session
from app.pipeline import Pipeline
from app.db.model import Collection, Document
from app.middleware.jwt import get_current_user

router = APIRouter(prefix="/collection", tags=["collection"])

pipelines = dict()


def get_or_create_pipeline(collection_id: str):
    pipeline = pipelines.get(collection_id)

    if pipeline is None:
        pipeline = Pipeline(collection_id)
        pipelines[collection_id] = pipeline

    return pipeline


@router.get("/all")
async def get_collections(
    user: User = Depends(get_current_user), db: Session = Depends(get_db)
) -> list[CollectionResponse]:
    collections = db.query(Collection).filter(Collection.user_id == user.id).all()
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
    collection_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    collection = (
        db.query(Collection)
        .filter(Collection.id == collection_id, Collection.user_id == user.id)
        .first()
    )
    if not collection:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Collection not found"
        )
    get_or_create_pipeline(str(collection_id))
    return CollectionResponse(
        id=collection.id,
        collection_name=collection.collection_name,
        user_id=collection.user_id,
    )


@router.post("/create")
async def create_collection(
    request: CreateCollectionRequest,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    collection_name = request.collection_name
    collection = Collection(collection_name=collection_name, user_id=user.id)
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
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    files: list[UploadFile] = File(...),
) -> UploadResponse:
    filenames = []
    contents = []
    pipeline = get_or_create_pipeline(str(collection_id))
    for file in files:
        filename = file.filename
        try:
            content = await file.read()
            if not content:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Uploaded file is empty",
                )
            filenames.append(filename)
            contents.append(content)
            doc = Document(filename=filename, collection_id=int(collection_id))
            db.add(doc)
            db.commit()
        except Exception as e:
            print(f"Upload error: {e}")
            HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Internal server error",
            )
        finally:
            await file.close()
    try:
        pipeline.add_document(contents, filenames)
        return UploadResponse(filename="", message="Upload Successful")
    except:
        HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        )


@router.delete("/{collection_id}")
async def delete_collection(
    collection_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    collection = db.query(Collection).filter(Collection.id == collection_id).first()

    if collection:
        db.delete(collection)
        db.commit()
        return {"message": "Collection deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Collection not found"
    )
