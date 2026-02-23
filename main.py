from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from prompt_builder import build_prompt
from model_client import get_completion

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class CompletionRequest(BaseModel):
    prefix: str
    suffix: str
    language: str

class CompletionResponse(BaseModel):
    completion: str

@app.post("/complete", response_model=CompletionResponse)
async def complete(req: CompletionRequest):
    prompt = build_prompt(req.prefix, req.suffix, req.language)
    completion = await get_completion(prompt)
    return CompletionResponse(completion=completion)