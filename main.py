import langchain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain.agents import create_agent
from tools import search_tool, wikipedia_tool, save_tool
from langchain_core.globals import set_verbose

load_dotenv()

class ResearchResponse(BaseModel):
    title: str
    summary: str
    sources: list[str]
    tools_used: list[str]
    
set_verbose(True)

llm = ChatOpenAI(
    model='gpt-3.5-turbo',
    temperature=0
)

System_prompt = """
        You are research assistant that will help genarate a resaerch paper.
        Answer user query and use neccessary tools.
        """
         
tools = [search_tool, wikipedia_tool, save_tool]
         
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=System_prompt,
    response_format=ResearchResponse
)

input = input("Enter your research query: ")

raw_response = agent.invoke(
    {
        "messages": [
            {
                'role': 'user', 
                'content': input
            }
        ]
    }
)

structured_response = raw_response["structured_response"]
print(structured_response.title)
print(structured_response.summary)
print(structured_response.sources)
print(structured_response.tools_used)