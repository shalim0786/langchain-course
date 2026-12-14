from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch


class Source(BaseModel):
    """Schema for a source used by the agent"""

    url: str = Field(description="The URL of the source")


class AgentResponse(BaseModel):
    """Schema for agent response with answer and sources"""

    answer: str = Field(description="The agent's answer to the query")

    sources: list[Source] = Field(
        default_factory=list,
        description="List of sources used to generate the answer",
    )


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)


tools = [TavilySearch()]


# STEP 1: Agent with tools
agent = create_agent(
    model=llm,
    tools=tools,
)


# STEP 2: LLM that produces structured output
structured_llm = llm.with_structured_output(AgentResponse)


def main():
    print("Hello from LangChain course")

    # STEP 1: Search
    result = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content="Search for three LangChain AI Engineer jobs. You just have to search."
                )
            ]
        }
    )

    print("\n--- SEARCH AGENT RESULT ---")
    print(result)

    # STEP 2: Convert search result into AgentResponse
    final_result = structured_llm.invoke(
        f"""
        Convert the following search result into the required response format.

        Search result:
        {result}
        """
    )

    print("\n--- STRUCTURED RESULT ---")
    print(final_result)


if __name__ == "__main__":
    main()