from .provider.openrouter import OpenRouterProvider
from .config import MODEL,get_api_key
from .factory.factory import AgentFactory

from .agent import financial, normal
from .tools import create_default_registry
from .enum.agent_type import AgentType


def main():
   registry = create_default_registry()      
   provider = OpenRouterProvider(get_api_key())

   agents = {
        AgentType.FINANCIAL: AgentFactory.create(
            agent_type=AgentType.FINANCIAL,
            client=provider,
            model=MODEL,
            tool_registry=registry,
            max_interations=2,
        ),

        AgentType.NORMAL: AgentFactory.create(
            agent_type=AgentType.NORMAL,
            client=provider,
            model=MODEL,
            tool_registry=registry,
        ),
    }   


   while True:
      user_input = input(f"Choose agent - avaiable options <{tuple(agent.value for agent in AgentType)}> or write (exit,quit to stop) : ").strip().lower()
      
      if user_input in ("exit","quit"):
         break
      
      try:
         selected_agent = AgentType(user_input)
      except ValueError:
         print("Invalid agent!")
         continue

      agent = agents[selected_agent]

      while True:         
         prompt = input(f"How can i help you I'm { selected_agent } agent. (text 0 for choose another agent) ? ")            

         if prompt == "0":
            print("Returning to agent selection ... \n")        
            break
      
         if not prompt:
            continue

         response = agent.run(prompt)
         print(f"\n{response}\n")
         

if __name__ == "__main__":
    main()
