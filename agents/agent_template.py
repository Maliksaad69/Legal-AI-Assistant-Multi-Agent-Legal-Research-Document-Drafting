from crewai import Agent, LLM

llm = LLM(
   "groq/openai/gpt-oss-120b",
   temperature = 0
)

agent = Agent(
    role="template Agent",
    goal = "",
    backstory="",
    llm = llm,
    tools =[],
    verbose=True
)