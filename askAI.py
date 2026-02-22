from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage
from pydantic import BaseModel, Field

load_dotenv()


class responseSchema(BaseModel):
    names: list[dict] = Field(description="Name of the movies")
    summary: str = Field(description="Short summary of the movie")
    genre: str = Field(description="genres each movie belongs to")


AImodel = ChatOpenAI(model="gpt-5", temperature=0)

tools = []

system = SystemMessage("You are a movie recommendation assistant")

agent = create_agent(model=AImodel, tools=tools, response_format=responseSchema)


def assistant(question: str):
    human = HumanMessage(question)

    message = [system, human]

    response = agent.invoke({"messages": message})

    return response
