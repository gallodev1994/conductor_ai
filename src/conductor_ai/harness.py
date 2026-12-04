from .llm import ask_model
from .trace import trace

class Harness:
   def __init__(self,client,model):
      self.client = client
      self.model = model
      self.messages = []

   def run(self,user_input):
      self.messages.append({
         "role": "user",
         "content": user_input
      })

      trace("harness","model","Sending message")

      reply = ask_model(
         self.client,
         self.model,
         self.messages
      )

      self.messages.append({
         "role": "assistant",
         "content": reply.content or "",
      })

      trace("model","harness","Response received")

      return reply.content or ""