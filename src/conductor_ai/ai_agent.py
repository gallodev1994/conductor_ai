
from .config import MODEL,get_api_key
from .harness import Harness
from .provider.openrouter import OpenRouterProvider


def main():

   with OpenRouterProvider(get_api_key()) as provider:           
      agent = Harness(provider,MODEL)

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
