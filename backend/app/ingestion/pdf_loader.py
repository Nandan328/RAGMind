from pypdf import PdfReader
import io


def load_pdf(filename, data):
    reader = PdfReader(io.BytesIO(data))
    docs = []
    try:
        for index, page in enumerate(reader.pages, start=1):
            text = page.extract_text()
            metadata = {"pageno": index, "source": filename, "doc_type": "PDF"}
            if text:
                docs.append({"text": text, "metadata": metadata})
    except:
        print("Error")
    
    return docs
