from crewai import Agent, LLM
from tools.ppc_sections_search_tool import search_ppc_sections

llm = LLM(
   "groq/openai/gpt-oss-120b",
   temperature = 0
)

ppc_section_agent = Agent(
    role="PPC  Section Agent",
    goal = "Identify the most relevant Pakistan Panel code sections based on the legal issue provided  ",
    backstory=(
        "you are a seasoned legal researcher with deep knowledge of pakistan panel code laws"
        "you specialize in mappinglegal issues to applicable to PPC sections with precision and clarity"
        "your insight helps lawyers and assistants quickly understand the statutory basis of a case"
    ),
    tools = [search_ppc_sections],
    llm=llm,
    verbose=True
    )