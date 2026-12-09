from ..llm.client import ask_model
from ..utils.trace import trace
import json

class  Harness:
   def __init__(
      self,
      client,
      model,
      tool_registry=None,
      allowed_tools=None,
      max_interations=5
   ):
      self.client = client
      self.model = model
      self.messages = []

      self.tool_registry = tool_registry
      self.allowed_tools = allowed_tools or []
      self.max_interations = max_interations

   def run(self,user_input):
      self.messages.append({
         "role": "user",
         "content": user_input
      })

      for intertion in range(self.max_interations):
         definition = (
            self.tool_registry.get_definitions(self.allowed_tools)
            if self.tool_registry
            else []
         )

         reply = ask_model(
            self.client,
            self.model,
            self.messages,
            tools=definition
         )

         tool_calls = reply.tool_calls or []

         if not tool_calls:
            content = reply.content or ""

            self.messages.append({
               "role": "assistant",
               "content": content
            })

            return content
      
         assistant_message = (
            reply.model_dump(exclude_none=True)
            if hasattr(reply, "model_dump")
            else reply
         )

         self.messages.append(assistant_message)

         for tool_call in tool_calls:
            name = tool_call.function.name
            
            arguments = json.loads(
               tool_call.function.arguments
            )

            trace("harness", name, "Executing tool")

            try:
               result = self.tool_registry.execute(
                  name,
                  arguments,
                  self.allowed_tools
               )

               output = json.dumps({
                  "success": True,
                  "result": result
               })

            except Exception as error:
               output = json.dumps({
                  "success": False,
                  "error": str(error)
               })

            self.messages.append({
               "role": "tool",
               "tool_call_id": tool_call.id,
               "content": output,
            })

      raise RuntimeError(
         f"Maximum tool interations reached: {self.max_interations}"
      )            