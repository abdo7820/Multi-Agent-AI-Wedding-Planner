# 💍 Multi-Agent AI Wedding Planner

<p align="center">
  <b>An Intelligent Multi-Agent System for Personalized Wedding Planning</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangChain-Agents-1C3C3C?logo=chainlink&logoColor=white" />
  <img src="https://img.shields.io/badge/LLM-OpenRouter-purple" />
  <img src="https://img.shields.io/badge/Search-Tavily-orange" />
  <img src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white" />
</p>

---

## 🏗️ System Architecture

<img width="1536" height="1024" alt="Multi-Agent AI Wedding Planner Architecture" src="https://github.com/user-attachments/assets/e48dd11d-f7b9-4c39-8b82-156fe5c2a7fd" />


---

## 📌 Overview

Planning a wedding involves coordinating multiple interconnected decisions, including venue selection, catering, photography, decoration, accommodation, transportation, budgeting, and scheduling.

Handling all these tasks manually can be time-consuming and overwhelming.

**Multi-Agent AI Wedding Planner** addresses this challenge through a collaborative AI architecture powered by LangChain and OpenRouter.

Instead of relying on a single AI agent to handle every task, the system uses a hierarchical multi-agent approach:

- A Main Wedding Planner Agent understands user requirements and coordinates the planning process.
- Specialized research agents handle different wedding planning domains.
- Tavily provides web search capabilities to retrieve relevant information.
- The Main Agent combines research findings into a comprehensive wedding plan.

The final result is a personalized planning document containing recommendations, budget considerations, and an actionable timeline.

## ✨ Key Features

### 🤖 Multi-Agent Collaboration
- Hierarchical multi-agent architecture.
- Centralized Main Agent orchestration.
- Specialized agents for independent research tasks.
- Tool-based agent delegation.
- Research integration and final response synthesis.

### 🔍 Intelligent Wedding Research
- Wedding venue discovery.
- Location and accommodation research.
- Catering recommendations.
- Photographer and decoration research.
- Music and entertainment recommendations.
- Wedding vendor discovery.

### 🎯 Personalized Planning

Customize generated plans according to:

- Couple or event name.
- Wedding location.
- Target wedding date.
- Number of guests.
- Budget range and currency.
- Wedding type.
- Preferred wedding styles.
- Planning priorities.
- Special requirements.
- Cultural and family traditions.
- Personal constraints.

### 💰 Budget and Timeline Planning

Generate planning recommendations covering:

- Budget allocation by category.
- Estimated planning considerations.
- Timeline from the current date to the wedding day.
- Potential risks and trade-offs.
- Outstanding decisions and questions.

### 🖥️ Interactive Streamlit Dashboard
- Structured wedding brief form.
- API configuration status.
- Planning overview and summary.
- Agent architecture visualization.
- Generated planning results.
- Session-based planning history.
- Markdown export functionality.

### 💻 Command-Line Interface
Run the wedding planner directly from the terminal without launching the Streamlit interface.

---

## 🏛️ System Architecture

The project follows a hierarchical multi-agent architecture where the Main Agent coordinates specialized agents through custom delegation tools.

### Architecture Workflow

```mermaid
flowchart TD
    U["User Requirements"] --> M["Main Wedding Planner Agent"]

    M --> D1["Delegate to SubAgent 1"]
    M --> D2["Delegate to SubAgent 2"]

    D1 --> A1["Venue & Location Research Agent"]
    D2 --> A2["Vendor, Budget & Timeline Agent"]

    A1 --> T1["Tavily Web Search"]
    A2 --> T2["Tavily Web Search"]

    T1 --> R1["Research Results"]
    T2 --> R2["Research Results"]

    R1 --> M
    R2 --> M

    M --> S["Result Synthesis"]
    S --> O["Personalized Wedding Plan"]

    O --> UI["Streamlit Dashboard / CLI"]
```

### Agent Responsibilities

| Component | Responsibility |
|---|---|
| Main Wedding Planner Agent | Understands requirements, delegates tasks, and synthesizes the final plan. |
| SubAgent 1 | Researches venues, locations, catering, and accommodation. |
| SubAgent 2 | Researches vendors, budgets, and wedding timelines. |
| Tavily Search Tool | Retrieves relevant web information for research agents. |

### Agent Communication

The Main Agent communicates with specialized agents through two custom delegation tools:

- `delegate_to_subagent1(query)`
- `delegate_to_subagent2(query)`

Each delegation tool invokes its corresponding agent, passes the research query, and returns the agent's response to the Main Agent.

This approach separates research responsibilities and allows the Main Agent to focus on planning and synthesis.

---

## 🧠 Agent Responsibilities

### 1. Main Wedding Planner Agent

The central orchestrator of the system.

**Responsibilities:**
- Understand user requirements.
- Analyze planning priorities.
- Determine necessary research tasks.
- Delegate research to specialized agents.
- Combine research findings.
- Generate a structured wedding plan.

### 2. Venue & Location Research Agent

Specialized in researching wedding locations and hospitality services.

**Research Areas:**
- Wedding venues.
- Event locations.
- Catering services.
- Accommodation options.

### 3. Vendor, Budget & Timeline Research Agent

Specialized in wedding service providers and planning logistics.

**Research Areas:**
- Photography and videography.
- Wedding decoration.
- Music and entertainment.
- Wedding attire.
- Budget considerations.
- Planning timelines.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent creation and orchestration |
| OpenRouter | LLM API integration |
| GPT-OSS-120B | Language model |
| Tavily | Web search and research |
| Streamlit | Interactive web interface |
| python-dotenv | Environment variable management |
| uv | Dependency and project management |

### LLM Configuration

The project uses the following model through OpenRouter:

```python
ChatOpenRouter(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)
```

Temperature is configured to encourage more consistent responses.

---

## 📁 Project Structure

```text
Multi-Agent-AI-Wedding-Planner/
│
├── assets/
│   └── architecture.png
│
├── src/
│   └── multi_agent_ai_wedding_planner/
│       │
│       ├── __init__.py
│       ├── agents.py
│       ├── models.py
│       ├── prompts.py
│       ├── tools.py
│       ├── cli.py
│       └── app.py
│
├── .env
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

### File Descriptions

| File | Description |
|---|---|
| `__init__.py` | Package initialization and CLI entry point. |
| `agents.py` | Defines specialized agents and delegation tools. |
| `models.py` | Configures the OpenRouter chat model. |
| `prompts.py` | Contains system prompts and agent instructions. |
| `tools.py` | Implements Tavily web search functionality. |
| `cli.py` | Provides the command-line execution interface. |
| `app.py` | Implements the Streamlit application and dashboard. |
| `pyproject.toml` | Project metadata and dependencies. |
| `uv.lock` | Dependency lock file. |

---

## ⚙️ How It Works

The complete workflow consists of eight steps:

**Step 1 — Requirement Collection**

The system collects wedding requirements, including location, date, guest count, budget, preferred styles, and planning priorities.

**Step 2 — Requirement Processing**

The application converts structured inputs into a detailed planning brief.

**Step 3 — Main Agent Initialization**

The Main Wedding Planner Agent receives the requirements and determines the necessary research tasks.

**Step 4 — Task Delegation**

The Main Agent delegates research through its custom tools:

- Venue and hospitality research.
- Vendor, budget, and timeline research.

**Step 5 — Web Research**

Each specialized agent uses Tavily to search for relevant information.

**Step 6 — Research Integration**

The specialized agents return their findings to the Main Agent.

**Step 7 — Final Plan Generation**

The Main Agent synthesizes the research into a structured wedding planning document.

**Step 8 — Result Presentation**

The generated plan is displayed through Streamlit or printed in the terminal.

---

## 🚀 Installation

### Prerequisites

Make sure you have:

- Python 3.10 or higher.
- Git.
- uv package manager.
- An OpenRouter API key.
- A Tavily API key.

### 1. Clone the Repository

```bash
git clone https://github.com/abdo7820/Multi-Agent-AI-Wedding-Planner.git
```

### 2. Navigate to the Project Directory

```bash
cd Multi-Agent-AI-Wedding-Planner
```

### 3. Create a Virtual Environment

```bash
uv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
uv sync
```

This installs the dependencies defined in `pyproject.toml` and synchronizes the environment with `uv.lock`.

---

## 🔑 Environment Variables

The project requires two API keys.

Create a `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### Getting API Keys

**OpenRouter**

https://openrouter.ai/

**Tavily**

https://tavily.com/

Make sure both keys are configured before running the application.

---

## ▶️ Usage

The project supports two execution modes.

### 1. Command-Line Interface (CLI)

Run:

```bash
uv run multi-agent-ai-wedding-planner
```

Enter your wedding requirements when prompted.

The Main Agent will coordinate specialized agents and display the generated wedding plan in the terminal.

### 2. Streamlit Web Application

Run:

```bash
uv run streamlit run src/multi_agent_ai_wedding_planner/app.py
```

Streamlit will launch the interactive wedding planning dashboard.

Open the local URL displayed in your terminal to access the application.

---

## 🖥️ Streamlit Application

The Streamlit application provides an interactive environment for creating and managing wedding planning briefs.

### Wedding Brief

Users can configure:

| Input | Description |
|---|---|
| Couple Name | Couple or project name |
| Location | Wedding location |
| Target Date | Planned wedding date |
| Guest Count | Expected number of guests |
| Event Scope | Ceremony, reception, destination wedding, or other event type |
| Currency | Planning currency |
| Budget Range | Minimum and maximum budget |
| Wedding Style | Preferred design and atmosphere |
| Planning Priorities | Main areas requiring attention |
| Must-Haves | Essential requirements |
| Traditions | Cultural and family considerations |
| Constraints | Restrictions and special considerations |

### Dashboard Capabilities

- Load a sample wedding brief.
- Check API configuration status.
- View wedding planning summaries.
- Generate personalized wedding plans.
- Review original requirements.
- Inspect agent architecture.
- Download generated plans as Markdown files.
- Review recent runs within the current application session.

---

## 📝 Example Input

```text
Couple Name: Amira and Noah

Location: Chicago, Illinois

Wedding Date: 2027-08-15

Guest Count: 120

Budget Range: USD 35,000 - 65,000

Event Scope: Ceremony and Reception

Preferred Styles:
- Modern
- Romantic
- Cultural Fusion

Planning Priorities:
- Venue Shortlist
- Vendor Research
- Budget Allocation
- Timeline

Must-Haves:
- Indoor-outdoor wedding venue.
- Vegetarian catering options.
- Live acoustic music.
- Guest transportation.
- Professional photography.

Constraints:
- Venue should be within 45 minutes
  of downtown.
- Avoid excessive floral expenses.

Traditions:
- Include a family tea ceremony.
- Include speeches from both families.
```

---

## 📄 Expected Output

The generated wedding plan is designed to include:

### 1. Executive Summary
A high-level overview of the wedding concept and planning strategy.

### 2. Venue Recommendations
Research-backed venue suggestions with supporting information and rationale.

### 3. Vendor Recommendations
Relevant service providers for photography, decoration, music, attire, and other requirements.

### 4. Budget Allocation
A proposed distribution of the available budget across wedding categories.

### 5. Wedding Timeline
An actionable planning schedule from the current date until the wedding day.

### 6. Risks and Trade-offs
Potential planning challenges, constraints, and alternative decisions.

### 7. Open Questions
Additional information needed to improve the final plan.

**Note:** AI-generated recommendations, availability, and prices should be independently verified with the relevant providers before making bookings or financial commitments.

---

## 🔐 Security

API credentials should never be committed to GitHub.

- Store API keys in `.env`.
- Keep `.env` in `.gitignore`.
- Never hardcode API keys in Python files.
- Use environment variables for sensitive configuration.
- If an API key is accidentally exposed, revoke it and generate a replacement.

---

## 🔮 Future Improvements

Potential directions for extending the project:

- [ ] Introduce LangGraph for advanced agent orchestration.
- [ ] Add persistent conversation memory.
- [ ] Implement human-in-the-loop approval.
- [ ] Add structured outputs using Pydantic.
- [ ] Implement agent evaluation and performance monitoring.
- [ ] Add automated vendor comparison and ranking.
- [ ] Introduce budget optimization algorithms.
- [ ] Add calendar integration for wedding scheduling.
- [ ] Implement database-backed storage for planning sessions.
- [ ] Add automated verification of vendor availability and pricing.
- [ ] Improve observability and agent execution tracing.

---

## 👨‍💻 Author

**Abdelrahman Mohamed**

AI Engineer | AI Student

- GitHub: [@abdo7820](https://github.com/abdo7820)
- Project Repository: [Multi-Agent AI Wedding Planner](https://github.com/abdo7820/Multi-Agent-AI-Wedding-Planner)

---

<p align="center">
  <b>Built with Python, LangChain, OpenRouter, and Tavily.</b>
  <br>
  Turning complex wedding planning into an intelligent multi-agent experience.
</p>
