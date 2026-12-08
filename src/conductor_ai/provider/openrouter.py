from openrouter import OpenRouter

class OpenRouterProvider:

   def __init__(self, api_key:str): 
      self.client = OpenRouter(api_key=api_key)
   
   def generate(self, model: str, messages: list, tools=None):
      response = self.client.chat.send(
         model=model,
         messages=messages,
         tools=tools or [],
         parallel_tool_calls=False, # 1 call
         stream=False,
      )

      return response

   def close(self):
      self.client.close()

   def __enter__(self):
      return self

   def __exit__(self, exec_type, exec_value, traceback):
      self.close()