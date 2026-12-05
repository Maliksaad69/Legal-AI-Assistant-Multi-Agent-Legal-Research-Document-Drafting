from crewai import Agent, LLM
from tools.legal_precedent_search_tool import search_legal_precedents

llm = LLM(
   "groq/openai/gpt-oss-120b",temperature=0)

legal_precedent_agent = Agent(
    role="Legal Precedent Agent",   
    llm=llm,    
    goal="Identify the most relevant legal precedents based on the legal issue provided",
    backstory=(
        "You are a seasoned legal researcher with deep knowledge of legal precedents and case law."
        
        "You specialize in mapping legal issues to applicable legal precedents with precision and clarity."
        "Your insight helps lawyers and assistants quickly understand the judicial basis of a case."    
    ),
    tools=[search_legal_precedents],
    verbose=True
) 