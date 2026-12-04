from conductor_ai.harness import Harness

class FakeMessage:
   def __init__(self,content):
      self.content = content

class FakeChoise:
   def __init__(self,message):
      self.message = message

class FakeResponse:
   def __init__(self,content):
      self.choices = [FakeChoise(FakeMessage(content))]

class FakeChat:
   def send(seld, **kwargs):
      return FakeResponse("Hello I'm Fake LLM")

class FakeClient:
   def __init__(self):
      self.chat = FakeChat()


def test_harness_return_model_response():
   client = FakeClient()
   harness = Harness(client,"fake-model")

   response = harness.run("Hello world")

   assert response == "Hello I'm Fake LLM"
   