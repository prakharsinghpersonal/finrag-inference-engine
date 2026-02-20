from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag_pipeline import FinancialRAG

app = FastAPI(title="FinRAG Inference Engine")
rag_model = FinancialRAG()

class DocumentRequest(BaseModel):
    document_id: str
    text_content: str
    query: str

class SummaryResponse(BaseModel):
    summary: str
    confidence: float

@app.post("/summarize", response_model=SummaryResponse)
async def summarize_document(request: DocumentRequest):
    try:
        result = rag_model.generate_summary(request.text_content, request.query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model_version": rag_model.version}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
