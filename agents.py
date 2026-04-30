import os
from crewai import Agent, LLM
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="openrouter/nvidia/nemotron-3-super-120b-a12b:free",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.7
)

interviewer = Agent(
    role="Interviewer",
    goal="Conduct adaptive interview",
    backstory="You ask smart adaptive questions.",
    llm=llm
)

evaluator = Agent(
    role="Evaluator",
    goal="Evaluate answers in JSON",
    backstory="You return structured scores.",
    llm=llm
)

coach = Agent(
    role="Coach",
    goal="Provide actionable feedback",
    backstory="You analyze patterns.",
    llm=llm
)