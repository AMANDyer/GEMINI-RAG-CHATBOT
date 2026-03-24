# src/llm.py
import google.generativeai as genai
from src.config import GEMINI_API_KEY, MODEL_NAME
from src.utils import calculate_cost

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

def generate_answer(query: str, context: str, history: list):
    full_prompt = f"""You are a helpful expert on Agentic Commerce 2026.
Use ONLY the context below to answer accurately. Cite stats when possible.

Context:
{context}

Previous conversation:
{history}

Question: {query}
Answer:"""
    
    response = model.generate_content(full_prompt, generation_config={"temperature": 0.7})
    
    prompt_tokens = response.usage_metadata.prompt_token_count
    output_tokens = response.usage_metadata.candidates_token_count
    cost = calculate_cost(prompt_tokens, output_tokens)
    
    return response.text, prompt_tokens, output_tokens, cost