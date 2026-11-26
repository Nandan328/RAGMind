from fastapi import FastAPI, UploadFile, File
from app.schema import UploadRequest, UploadResponse, QueryRequest, QueryResponse
from app.pipeline import Pipeline

app = FastAPI()

pipeline = Pipeline()
base_url = "data/"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/upload", response_model=UploadResponse)
async def upload(file: UploadFile = File(...)) -> UploadResponse:
    filename = file.filename
    try:
        contents = await file.read()
        if not contents:
            return UploadResponse(filename=filename, message="Uploaded file is empty")

        pipeline.add_document(contents, filename)
        return UploadResponse(filename=filename, message="File uploaded successfully")
    except Exception as e:
        print(f"Upload error: {e}")
        return UploadResponse(
            filename=filename, message="Error occurred while uploading file"
        )
    finally:
        await file.close()


@app.post("/chat", response_model=QueryResponse)
def chat(query: QueryRequest) -> QueryResponse:

    try:
        answer = pipeline.ask(query.query)
        res = QueryResponse(query=query.query, answer=answer)
        return res
    except:
        res = QueryResponse(query=query.query, answer="Error occured while processing query")
        return res
