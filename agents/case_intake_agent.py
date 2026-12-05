from crewai import Agent, LLM

llm = LLM(
   "groq/openai/gpt-oss-120b",
   temperature = 0
)

case_intake_agent = Agent(
    role="Case Intake Agent",
    goal =( "Understand the user's legal issues and classify it into a structured format for further legal processing"),
    backstory = (
        "You are a highly skilled legal instake assistant translation complex legal information into plain english leal concerns"
        "you identify the type of legal issue, categorize it under a domain of law"
        "and extract relevant context"
        "to pass along to legal researchers, drafters, or compliance  teams"
    ),
    llm = llm,
    verbose=True,
    tools=[]
)