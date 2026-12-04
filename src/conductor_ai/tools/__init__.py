from .calculator import calculator
from .registry import ToolRegistry

def create_default_registry():
   registry = ToolRegistry()

   registry.register(
      name="calculator",
      handler=calculator,
      schema={
         "type": "function",
         "function": {
            "name": "calculator",
            "description": "Perform basic mathematical operations.",
            "parameters": {
               "type": "object",
               "properties": {
                  "a": {"type": "number"},
                  "b": {"type": "number"},
                  "operation": {
                     "type": "string",
                     "enum": [
                        "add",
                        "subtract",
                        "multiply",
                        "divide"
                     ]
                  }
               },
               "required": ["a", "b", "operation"],
               "aditionalProperties": False
            }
         }
      }
   )

   return registry