
from pydantic import BaseModel
from typing import List

class HealthResponse(BaseModel):
    status: str = "ok"

class MLPredictRequest(BaseModel):
    text: str

class MLPredictResponse(BaseModel):
    label: str
    score: float

class LLMMessage(BaseModel):
    role: str
    content: str

class LLMChatRequest(BaseModel):
    model: str
    messages: List[LLMMessage]

class LLMChatResponse(BaseModel):
    model: str
    answer: str
