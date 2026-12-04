
from .config import MODEL,get_api_key
from .harness import Harness
from .provider.openrouter import OpenRouterProvider
from .tools import create_default_registry


def main():
   registry = create_default_registry()
   
   with OpenRouterProvider(get_api_key()) as provider:           
      agent = Harness(
         client=provider,
         model=MODEL,
         tool_registry=registry,
         allowed_tools=["calculator"],
      )
      

      while True:
         user_input = input("you -> ").strip()
         
         if user_input.lower() in ("exit","quit"):
            break

         if not user_input:
            continue

         response = agent.run(user_input)

         print(response)



if __name__ == "__main__":
    main()
