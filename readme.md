#  Legal AI Assistant — Multi-Agent Legal Research & Document Drafting

An AI-powered legal assistant built using **CrewAI** that automates legal case analysis, IPC section retrieval, legal precedent research, and legal document drafting through a coordinated multi-agent workflow.

The system uses specialized AI agents, each responsible for a specific stage of the legal research process, to transform user-provided legal issues into structured legal information and draft documents.

##  Key Features

- **Multi-Agent Architecture:** Specialized agents coordinated through CrewAI.
- **Case Intake & Analysis:** Extracts relevant information, facts, and context from user queries.
- **IPC Section Retrieval:** Retrieves relevant sections of the Pakistan Penal Code (IPC) using Retrieval-Augmented Generation (RAG).
- **Legal Precedent Research:** Searches for relevant historical cases and legal precedents using Tavily.
- **Automated Legal Drafting:** Generates structured legal documents using findings from the research agents.
- **Interactive Interface:** Streamlit-based interface for submitting legal queries and viewing results.

##  System Architecture

The application follows a multi-agent architecture orchestrated by CrewAI.

### Workflow

1. User submits a legal issue, case description, or query through Streamlit.
2. The Case Intake Agent extracts relevant facts and identifies the legal context.
3. The IPC Section Agent searches the IPC knowledge base for applicable legal sections.
4. The Legal Precedent Agent searches for relevant case law and precedents using Tavily.
5. The Document Drafting Agent uses the collected information to generate a structured legal document.
6. The application returns the generated document or legal information to the user.

### Architecture Diagram

![System Architecture](Legal AI Assistant Workflow Diagram.png)

## 🤖 AI Agents

| Agent | Responsibility | Task |
|---|---|---|
| Case Intake Agent | Understands the user's legal issue and extracts key facts | Case Intake Task |
| IPC Section Agent | Identifies relevant IPC sections using RAG | IPC Section Search Task |
| Legal Precedent Agent | Finds relevant legal cases and precedents | Legal Precedent Search Task |
| Document Drafting Agent | Generates structured legal documents | Legal Document Drafting Task |

### Agent 1: Case Intake Agent

**Purpose:** Understand and structure the legal issue provided by the user.

Responsibilities:
- Analyze the user's legal query.
- Extract important facts and circumstances.
- Identify the nature of the legal issue.
- Prepare structured context for downstream agents.

### Agent 2: IPC Section Agent

**Purpose:** Retrieve relevant legal provisions.

Responsibilities:
- Search the IPC knowledge base.
- Retrieve potentially applicable legal sections.
- Provide relevant section references and descriptions.
- Return contextual information to the drafting workflow.

**Technology:** Retrieval-Augmented Generation (RAG).

### Agent 3: Legal Precedent Agent

**Purpose:** Research relevant legal precedents.

Responsibilities:
- Search for similar legal cases.
- Identify potentially relevant judicial decisions.
- Retrieve case information and references.
- Provide research findings to the drafting agent.

**Technology:** Tavily Search API.

### Agent 4: Legal Document Drafting Agent

**Purpose:** Generate structured legal documents.

Responsibilities:
- Consume the case intake information.
- Incorporate relevant IPC sections.
- Consider the retrieved legal precedents.
- Generate a structured legal document.
- Return the final response through the application.

##  Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| CrewAI | Multi-agent orchestration |
| Streamlit | Interactive frontend |
| RAG | Retrieval of relevant IPC sections |
| Tavily | Legal precedent search |
| LLM | Legal query understanding, reasoning and document generation |

##  Project Structure

```text
legal-ai-assistant/
│
├── app.py
│
├── agents/
│   ├── case_intake_agent.py
│   ├── ipc_section_agent.py
│   ├── legal_precedent_agent.py
│   └── document_drafting_agent.py
│
├── tasks/
│   ├── case_intake_task.py
│   ├── ipc_section_task.py
│   ├── legal_precedent_task.py
│   └── document_drafting_task.py
│
├── tools/
│   ├── ipc_search_tool.py
│   └── legal_precedent_search_tool.py
│
├── knowledge_base/
│   └── ipc_documents/
│
├── config/
│   ├── agents.yaml
│   └── tasks.yaml
│
├── docs/
│   └── architecture.png
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*The structure above is a suggested organization; adjust it to match the actual repository.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/legal-ai-assistant.git
cd legal-ai-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
# LLM Provider Configuration
GROQ_API_KEY=
COHERE_API_KEY=
TAVILY_API_KEY=
PERSIST_DIR=
PPC_COLLECTION_NAME=
PPC_JSON_PATH=

```

Use the environment variable names expected by your actual application.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## 🔍 Example Use Case

**User Query:**

A user submits a description of a legal dispute and requests assistance identifying potentially applicable legal provisions and similar cases.

**System Processing:**

1. Case Intake Agent extracts the facts.
2. IPC Section Agent retrieves potentially relevant legal provisions.
3. Legal Precedent Agent searches for similar cases.
4. Document Drafting Agent combines the research findings.

**Expected Output:**

- Structured case summary.
- Relevant legal section references.
- Potentially relevant case precedents.
- Draft legal document or legal information report.

##  Project Objectives

- Automate repetitive legal research activities.
- Improve accessibility to legal information.
- Reduce manual effort in identifying relevant legal provisions.
- Assist with finding relevant legal precedents.
- Accelerate the preparation of structured legal documents.
- Demonstrate practical applications of multi-agent AI systems.

##  Future Enhancements

- Support additional legal jurisdictions and legislation.
- Integrate more authoritative legal databases.
- Add document upload and PDF analysis.
- Introduce source citations and verification.
- Implement human review and approval workflows.
- Add conversation history and case management.
- Improve retrieval accuracy through evaluation and feedback.

##  Disclaimer

This project is intended for legal research assistance and document drafting support. It does not replace qualified legal professionals or constitute formal legal advice.

All generated legal information, statutory references, and precedents should be independently verified against authoritative legal sources before use.

##  Built With

**Python · CrewAI · Streamlit · RAG · Tavily · LLMs**

