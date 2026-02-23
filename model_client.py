import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder:1.3b"

async def get_completion(prompt: dict) -> str:
    # Build FIM format for DeepSeek Coder
    fim_prompt = f"<｜fim▁begin｜>{prompt['prefix']}<｜fim▁hole｜>{prompt['suffix']}<｜fim▁end｜>"
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(OLLAMA_URL, json={
            "model": MODEL_NAME,
            "prompt": fim_prompt,
            "stream": False,
            "options": {
                "temperature": 0.1,  # low = more deterministic, better for code
                "num_predict": 100   # max tokens to generate
            }
        })
        
        data = response.json()
        return data.get("response", "")