from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import json
import re
import base64
import os
import urllib.parse

app = FastAPI(title="AI NPC & Asset Forge API")

# Configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Replace with your actual local Ollama API URL
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:14b"

class GenerateRequest(BaseModel):
    world: str
    role: str

class GenerateResponse(BaseModel):
    name: str
    background: str
    visual_prompt: str
    dialogue_tree: dict
    image_url: str

def parse_json_from_llm(response_text: str) -> dict:
    """Extracts JSON from LLM response, handling markdown blocks."""
    try:
        # Try to parse directly first
        return json.loads(response_text)
    except json.JSONDecodeError:
        pass
        
    # Attempt to extract from markdown blocks
    match = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", response_text)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            pass
            
    raise ValueError("Failed to parse valid JSON from LLM response.")

def generate_image_pollinations(prompt: str) -> str:
    """Generates an image using Pollinations.ai API and returns a Base64 Data URL."""
    # Using Pollinations as a reliable alternative that doesn't require tokens and is rarely blocked
    encoded_prompt = urllib.parse.quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=512&height=512&nologo=true"
    
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        
        # Convert raw bytes to Base64
        image_bytes = response.content
        base64_encoded = base64.b64encode(image_bytes).decode('utf-8')
        return f"data:image/jpeg;base64,{base64_encoded}"
    except Exception as e:
        print(f"Image Generation API Error: {e}")
        # Fallback to placeholder
        return "https://placehold.co/512x512/1a1a1a/00ffcc.png?text=Image+Gen+Failed"

@app.post("/api/generate", response_model=GenerateResponse)
async def generate_npc(request: GenerateRequest):
    system_prompt = f"""
    You are an expert game narrative designer and character creator.
    Your task is to create a detailed NPC based on the provided world setting and character role.
    
    You MUST respond with a valid JSON object ONLY. Do not include any conversational text outside the JSON.
    The JSON structure must exactly match the following format:
    {{
      "name": "The character's name",
      "background": "A detailed 1-2 paragraph background story",
      "visual_prompt": "A highly descriptive Stable Diffusion prompt (e.g., 'masterpiece, high quality, 1girl, cyberpunk merchant, neon lights, highly detailed')",
      "dialogue_tree": {{
         "start": {{
            "text": "NPC's greeting line",
            "options": [
               {{ "text": "Player response 1", "next": "node1" }},
               {{ "text": "Player response 2", "next": "node2" }}
            ]
         }},
         "node1": {{
            "text": "NPC's reply to response 1",
            "options": []
         }},
         "node2": {{
            "text": "NPC's reply to response 2",
            "options": []
         }}
      }}
    }}
    """
    
    user_prompt = f"World: {request.world}\nRole: {request.role}"
    
    payload = {
        "model": MODEL_NAME,
        "prompt": user_prompt,
        "system": system_prompt,
        "stream": False,
        "options": {
            "temperature": 0.7,
        }
    }
    
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=300)
        response.raise_for_status()
        data = response.json()
        llm_output = data.get("response", "")
        
        parsed_data = parse_json_from_llm(llm_output)
        
        # Generate image via Pollinations API
        print("Generating image for prompt:", parsed_data.get("visual_prompt", "No prompt"))
        image_data_url = generate_image_pollinations(parsed_data.get("visual_prompt", "cyberpunk character portrait"))
        parsed_data["image_url"] = image_data_url
        
        return parsed_data
        
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Ollama API connection error: {str(e)}")
    except ValueError as e:
        # For debug purposes, print the raw output
        print("Raw LLM Output:", llm_output)
        raise HTTPException(status_code=500, detail=f"Invalid output format from LLM: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
