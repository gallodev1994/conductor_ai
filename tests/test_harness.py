from conductor_ai.core.harness import Harness

class FakeMessage:
   def __init__(self,content, tool_calls=None):
      self.content = content
      self.tool_calls = tool_calls

class FakeChoise:
   def __init__(self,message):
      self.message = message

class FakeResponse:
   def __init__(self,content):
      self.choices = [FakeChoise(FakeMessage(content))]

class FakeChat:
   def send(self, **kwargs):
      return FakeResponse("Hello I'm Fake LLM")

class FakeClient:
   def __init__(self):
      self.chat = FakeChat()

   def generate(self, model: str, messages: list, tools=None):
      response = self.chat.send(
         model=model,
         messages=messages,
         tools=tools or [],
         parallel_tool_calls=False, # 1 call
         stream=False,
      )

      return response


def test_harness_return_model_response():
   client = FakeClient()
   harness = Harness(client,"fake-model")

   response = harness.run("Hello world")

   assert response == "Hello I'm Fake LLM"
   