# Simple wrapper around OpenAI; replace or extend for other providers.
# Wrapper for OpenAI ChatCompletion. Returns assistant content or canned response if API key not set.
import os
try:
    import openai
except Exception:
    openai = None

OPENAI_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('LLM_MODEL', 'gpt-4o')

if OPENAI_KEY and openai:
    openai.api_key = OPENAI_KEY

def chat_completion(messages, model=MODEL, temperature=0.2):
    if not OPENAI_KEY or not openai:
        return {'content': '[LLM disabled] Set OPENAI_API_KEY to enable real LLM.'}
    resp = openai.ChatCompletion.create(model=model, messages=messages, temperature=temperature)
    return {'content': resp.choices[0].message.content}
