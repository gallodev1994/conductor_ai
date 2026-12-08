from ..enum.agent_type import AgentType
from ..agent.financial import FinancialAgent
from ..agent.normal import NormalAgent
from ..core.harness import Harness

class AgentFactory:

    @staticmethod
    def create(agent_type, client, model, tool_registry, **kwargs):

        match agent_type:

            case AgentType.FINANCIAL:
                harness = Harness(
                    client=client,
                    model=model,
                    tool_registry=tool_registry,
                    allowed_tools=["calculator"],
                    **kwargs
                )

                return FinancialAgent(harness)

            case AgentType.NORMAL:
                harness = Harness(
                    client=client,
                    model=model,
                    tool_registry=tool_registry,
                    allowed_tools=[],
                    **kwargs
                )

                return NormalAgent(harness)

            case _:
                raise ValueError(f"Unsupported agent: {agent_type}")