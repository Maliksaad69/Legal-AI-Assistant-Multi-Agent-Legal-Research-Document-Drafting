from crewai import Crew
from agents.case_intake_agent import case_intake_agent
from agents.ppc_section_agent import ppc_section_agent
from agents.legal_precedent_agent import legal_precedent_agent
from agents.case_intake_agent import case_intake_agent

from tasks.case_intake_task import case_intake_task
from tasks.ppc_section_task import ipc_section_task
from tasks.legal_precedent_task import legal_precedent_task
from tasks.case_intake_task import case_intake_task

legal_assistant_crew = Crew(
    agents = [case_intake_agent, ppc_section_agent, legal_precedent_agent],
    tasks = [case_intake_task, ipc_section_task, legal_precedent_task],
    initial_task = case_intake_task,
    verbose = True
)