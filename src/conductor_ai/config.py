import os

# You can set with avaiable MODEL in openrouter
MODEL = "deepseek/deepseek-chat-v3.1"

def get_api_key():
   api_key = os.getenv("OPENROUTER_API_KEY")
   
   if not api_key:
      raise RuntimeError("OPENROUTER_API_KEY not configured.")

   return api_key