from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from tools import tools

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]



llm = ChatOpenAI(model_name="gpt-5.4-mini")
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())


agent = create_agent(
    model=llm,
    tools=tools,
    response_format=ResearchResponse,
    system_prompt=f"""
You are a research assistant.
Use tools when useful.
Your final answer must be valid JSON matching this schema:
{parser.get_format_instructions()}""")

query = input("What can i help you research today? ")
raw_response = agent.invoke({"messages": [{"role": "user","content": query}]})
structured_response = parser.parse(raw_response["messages"][-1].content)


try:
    structured_response = parser.parse(raw_response["messages"][-1].content)
    print(structured_response)
except Exception as e:
    print("Error parsing response:", e, "Raw response:", raw_response)