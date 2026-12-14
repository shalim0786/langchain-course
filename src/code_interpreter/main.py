from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_experimental.tools import PythonAstREPLTool
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
)

tools = [PythonAstREPLTool()]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
        "You are a Python data analysis and computation assistant. "
        "Use the Python REPL tool to write and execute clean Python code to solve problems accurately."
    ),
)


def main() -> None:
    query = "Calculate the compound interest on 150000 at 8.5% annual rate compounded quarterly for 4 years, and print a year-by-year breakdown."
    result = agent.invoke({"messages": [HumanMessage(content=query)]})
    print("\n--- CODE INTERPRETER RESULT ---")
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
