class ToolRegistry:

   def __init__(self):
      self._tools = {}

   def register(self, name, handler, schema):
      if name in self._tools:
         raise ValueError(f"Tool already registered: {name}")

      self._tools[name] = {
         "handler": handler,
         "schema": schema,
      }

   def get_definitions(self, allowed_tools=None):
      allowed = set(allowed_tools or [])

      return [
         tool["schema"]
         for name,tool in self._tools.items()
         if name in allowed
      ]

   def execute(self, name, arguments, allowed_tools=None):
      allowed = set(allowed_tools or [])

      if name not in allowed:
         raise PermissionError(f"Tool not allowed: {name}")

      if name not in self._tools:
        raise ValueError(f"Unknown tool: {name}")

      return self._tools[name]["handler"](**arguments) 