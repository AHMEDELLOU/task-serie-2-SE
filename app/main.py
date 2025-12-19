
from fastapi import FastAPI
from .schemas import (
    HealthResponse, MLPredictRequest, MLPredictResponse,
    LLMChatRequest, LLMChatResponse
)
from .model import predict
from .llm_client import chat

app = FastAPI(title="SE Sz1 Sem2 TS1")

@app.get("/health", response_model=HealthResponse)
def health():
    return {"status": "ok"}

@app.post("/v1/ml/predict", response_model=MLPredictResponse)
def ml_predict(req: MLPredictRequest):
    label, score = predict(req.text)
    return {"label": label, "score": score}

@app.post("/v1/llm/chat", response_model=LLMChatResponse)
def llm_chat(req: LLMChatRequest):
    answer = chat(req.model, req.messages)
    return {"model": req.model, "answer": answer}
