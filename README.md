# Agentic AI Demonstration

A collection of **6 Agentic AI programs** built with the **agno** framework, showcasing different agentic patterns: single agents, sequential workflows, multi-agent teams, and autonomous tool-using agents. Each script demonstrates how an LLM can reason, plan, use tools, and produce real-world outputs.

---

## Quick Navigation

| Section | Description |
|---------|-------------|
| [What is Agentic AI?](#what-is-agentic-ai) | Core concepts explained simply |
| [Project Structure](#project-structure) | All scripts at a glance |
| [Core Building Blocks](#core-building-blocks) | Agent, Tool, Workflow, Team |
| [Script-by-Script Guide](#script-by-script-guide) | Deep dive into each program |
| [Comparison Summary](#comparison-summary) | Side-by-side feature table |
| [Output Files](#output-files) | What gets generated |
| [Setup & Installation](#setup--installation) | How to run everything |
| [Notes & Limitations](#notes--limitations) | Things to keep in mind |

---

## What is Agentic AI?

Traditional AI responds to a prompt and stops. **Agentic AI** goes further: an agent can **reason**, **plan**, **call tools**, **observe results**, and **iterate** until a goal is met.

```
User Request
     |
     v
┌─────────────┐
│   AGENT     │──► decides which tool to use
│  (LLM +     │──► calls the tool
│  Instructions)──► observes the result
└─────────────┘──► repeats or gives final answer
     |
     v
Final Output
```

### Key Concepts

| Term | Simple Definition |
|------|-------------------|
| **Agent** | An LLM given a role, instructions, and access to tools. It decides what to do. |
| **Tool** | A Python function the agent can call (web search, calculator, file save, etc.). |
| **Workflow** | Agents chained in sequence — output of one becomes input of the next. |
| **Team** | Multiple agents working in parallel or coordinating on a task. |

---

## Project Structure

```
Agentic-AI-Demonstration/
├── 01_Stock_Finance_Report_Generator.py   # Single agent + finance tools
├── 02_Blog_Writer.py                      # Sequential: Researcher → Writer → Editor
├── 03_Data_Analyst.py                     # Autonomous agent: inspect, calc, chart, save
├── 04_Event_Management_Workflow.py        # Sequential: Planner → Reviewer
├── 05_Ai_Models_Launch_News_Maker.py      # Single agent + news tools
├── Detective_Game.py                      # Multi-agent team: mystery game
├── data/
│   └── sales.csv                          # Sample sales data for script 03
├── output/                                # Generated reports & images go here
├── requirements.txt                       # Python dependencies
└── .env                                   # API keys (GOOGLE_API_KEY, GROQ_API_KEY)
```

---

## Core Building Blocks

### 1. Agent
The brain. It receives instructions and can call tools. Example:
> "You are a financial report generator. Use YFinanceTools to get stock data and ReasoningTools to analyze it."

### 2. Tool
A capability the agent can invoke. Examples used in this project:
- **Web search** (Google News, DuckDuckGo-style search)
- **YFinance** (stock prices, financials)
- **Reasoning** (chain-of-thought analysis)
- **File I/O** (save markdown, save images)
- **Data inspection** (read CSV, calculate stats, generate charts)

### 3. Workflow
A directed graph of agents. Output flows from one to the next:
```
Agent A → Tool → Result → Agent B → Tool → Final Output
```

### 4. Team
Multiple specialist agents working together, often in parallel:
```
Coordinator → [Researcher | Analyst | Voice Analyst] → Combined Report
```

---

## Script-by-Script Guide

---

### 01. Stock Finance Report Generator

**Pattern:** Single Agent with Tools  
**Model:** Google Gemini  
**Output:** Streamed markdown report (printed to console)

#### Purpose
Generates a financial report for a given stock ticker by fetching real-time market data and applying reasoning to analyze it.

#### Agentic Flow (Mermaid)

```mermaid
flowchart TD
A[User provides stock ticker] --> B[Stock Finance Agent]
B --> C[YFinanceTools: fetch stock data]
C --> D[ReasoningTools: analyze & reason]
D --> E[Stream final markdown report]
E --> F[Display to user]
```

#### Agentic Flow (ASCII)

```
Stock Ticker Input
     |
     v
Stock Finance Agent (Gemini)
     |
     v
YFinanceTools (market data)
     |
     v
ReasoningTools (analysis)
     |
     v
Final Markdown Report (streamed)
```

#### Agents & Tools

| Component | Role |
|-----------|------|
| **Stock Finance Agent** | Decides what data to fetch and how to interpret it |
| YFinanceTools | Retrieves stock price, history, and financials |
| ReasoningTools | Applies logical reasoning to the raw data |

#### Input → Output
- **Input:** Stock ticker symbol (e.g., `AAPL`, `TSLA`)
- **Output:** A detailed markdown financial report streamed to the console

#### ▶ How to Run
```bash
python 01_Stock_Finance_Report_Generator.py
```

---

### 02. Blog Writer

**Pattern:** Sequential Workflow (3 Agents)  
**Model:** Google Gemini  
**Output:** Final polished blog post (printed to console)

#### Purpose
Writes a complete blog post through a three-stage pipeline: research, writing, and editing. Each agent hands off to the next.

#### Agentic Flow (Mermaid)

```mermaid
flowchart TD
A[Blog Topic] --> B[Researcher Agent]
B --> C[Web Search Tools]
C --> D[Research Notes]
D --> E[Writer Agent]
E --> F[Draft Blog Post]
F --> G[Editor Agent]
G --> H[Polished Final Blog]
H --> I[Display to user]
```

#### Agentic Flow (ASCII)

```
Blog Topic
     |
     v
Researcher Agent
     |
     v
Web Search Tools
     |
     v
Research Notes
     |
     v
Writer Agent
     |
     v
Draft Blog Post
     |
     v
Editor Agent
     |
     v
Final Polished Blog
```

#### Agents & Tools

| Component | Role |
|-----------|------|
| **Researcher Agent** | Searches the web and gathers background info |
| **Writer Agent** | Drafts the blog post from research notes |
| **Editor Agent** | Reviews, proofreads, and polishes the draft |
| Web Search Tools (×4) | Fetch current information from the internet |

####  Input →  Output
- **Input:** Blog topic / title
- **Output:** A complete, editor-reviewed blog post

#### ▶ How to Run
```bash
python 02_Blog_Writer.py
```

---

### 03. Data Analyst

**Pattern:** Autonomous Single Agent  
**Model:** Google Gemini  
**Output:** `sales_analysis_report.md` + `monthly_revenue.png`

#### Purpose
Analyzes a sales CSV file autonomously. The agent decides which analyses to run, calculates statistics, generates a revenue chart, and saves everything to files.

#### Agentic Flow (Mermaid)

```mermaid
flowchart TD
A[sales.csv] --> B[Data Analyst Agent]
B --> C[inspect: read CSV structure]
B --> D[calculate: statistics]
B --> E[chart: monthly revenue]
C --> F[Analysis Results]
D --> F
E --> G[monthly_revenue.png]
F --> H[save: sales_analysis_report.md]
G --> H
H --> I[Output files saved]
```

#### Agentic Flow (ASCII)

```
sales.csv
     |
     v
Data Analyst Agent (Gemini)
     |
     +------> inspect (read CSV)
     |
     +------> calculate (statistics)
     |
     +------> chart (monthly revenue PNG)
     |
     v
save to sales_analysis_report.md
     |
     v
Output: report + chart image
```

#### Agents & Tools

| Component | Role |
|-----------|------|
| **Data Analyst Agent** | Autonomously plans and executes the analysis |
| inspect | Reads and understands the CSV structure |
| calculate | Computes revenue, averages, totals |
| chart | Generates `monthly_revenue.png` |
| save | Writes `sales_analysis_report.md` |

####  Input →  Output
- **Input:** `data/sales.csv` (sample sales dataset)
- **Output:** 
- `output/sales_analysis_report.md`
- `output/monthly_revenue.png`

#### ▶ How to Run
```bash
python 03_Data_Analyst.py
```

---

### 04. Event Management Workflow

**Pattern:** Sequential Workflow (2 Agents)  
**Model:** Google Gemini  
**Output:** `event_plan.md`

#### Purpose
Creates a complete event plan. A Planning Agent drafts budget, schedule, and resources; a Review Agent then reviews and finalizes it.

#### Agentic Flow (Mermaid)

```mermaid
flowchart TD
A[Event Request] --> B[Planning Agent]
B --> C[Budget Tool]
B --> D[Schedule Tool]
B --> E[Resource Tool]
C --> F[Draft Event Plan]
D --> F
E --> F
F --> G[Review Agent]
G --> H[Final Event Plan]
H --> I[Save event_plan.md]
```

#### Agentic Flow (ASCII)

```
Event Request
     |
     v
Planning Agent
     |
     v
Budget + Schedule + Resource tools
     |
     v
Review Agent
     |
     v
Final Event Plan
     |
     v
Save event_plan.md
```

#### Agents & Tools

| Component | Role |
|-----------|------|
| **Planning Agent** | Creates initial budget, schedule, and resource allocation |
| **Review Agent** | Reviews the plan and produces the final version |
| Budget Tool | Calculates event costs |
| Schedule Tool | Builds the timeline |
| Resource Tool | Allocates staff, venue, equipment |
| Save Tool | Writes `event_plan.md` |

####  Input →  Output
- **Input:** Event details (type, date, attendees, etc.)
- **Output:** `output/event_plan.md`

#### ▶ How to Run
```bash
python 04_Event_Management_Workflow.py
```

---

### 05. AI Models Launch News Maker

**Pattern:** Single Agent with Multiple Tools  
**Model:** Groq  
**Output:** `ai_models_YYYY_MM.md` (monthly AI news digest)

#### Purpose
Creates a monthly newsletter about AI model launches by searching the web, aggregating news, and saving it as a markdown file.

#### Agentic Flow (Mermaid)

```mermaid
flowchart TD
A[Monthly Request] --> B[AI News Agent]
B --> C[OpenRouter: model launches]
B --> D[Ollama: local model news]
B --> E[Google News: latest articles]
C --> F[Aggregated News]
D --> F
E --> F
F --> G[Save ai_models_YYYY_MM.md]
G --> H[Newsletter file saved]
```

#### Agentic Flow (ASCII)

```
Monthly Request
     |
     v
AI News Agent (Groq)
     |
     +------> OpenRouter (model launches)
     |
     +------> Ollama (local model news)
     |
     +------> Google News (latest articles)
     |
     v
Aggregated AI News
     |
     v
Save ai_models_YYYY_MM.md
```

#### Agents & Tools

| Component | Role |
|-----------|------|
| **AI News Agent** | Coordinates search across multiple sources and writes the digest |
| OpenRouter | Fetches new AI model releases |
| Ollama | Checks local/open-source model updates |
| Google News | Pulls latest AI news articles |
| Save Tool | Writes the monthly markdown digest |

#### 📥 Input → 📤 Output
- **Input:** None (runs on schedule / current month)
- **Output:** `output/ai_models_YYYY_MM.md`

#### ▶ How to Run
```bash
python 05_Ai_Models_Launch_News_Maker.py
```

---

### 06. Detective Game

**Pattern:** Multi-Agent Team  
**Model:** Groq  
**Output:** Interactive mystery game (console-based)

#### Purpose
A text-based detective mystery where multiple specialized agents (CCTV analyst, door log analyst, statement analyst) collaborate to solve a crime.

#### Agentic Flow (Mermaid)

```mermaid
flowchart TD
A[Crime Scene] --> B[Detective Team Leader]
B --> C[CCTV Analyst Agent]
B --> D[Door Log Analyst Agent]
B --> E[Statement Analyst Agent]
C --> F[CCTV Evidence]
D --> G[Door Access Evidence]
E --> H[Witness Statements]
F --> I[Combined Case File]
G --> I
H --> I
I --> J[Detective Solution]
J --> K[Mystery Solved!]
```

#### Agentic Flow (ASCII)

```
Crime Scene
     |
     v
Detective Team Leader
     |
     +------> CCTV Analyst Agent
     |
     +------> Door Log Analyst Agent
     |
     +------> Statement Analyst Agent
     |
     v
Combined Case File
     |
     v
Detective Solution
```

#### Agents & Tools

| Component | Role |
|-----------|------|
| **Detective Team Leader** | Coordinates the investigation and synthesizes findings |
| CCTV Analyst Agent | Reviews camera footage for clues |
| Door Log Analyst Agent | Checks entry/exit records |
| Statement Analyst Agent | Evaluates witness/testimony consistency |

#### 📥 Input → 📤 Output
- **Input:** User choices during the interactive game
- **Output:** Solved mystery (game conclusion in console)

#### ▶ How to Run
```bash
python Detective_Game.py
```

---

## Comparison Summary

| # | Script | Pattern | Model | Tools Used | Output File | Run Command |
|---|--------|---------|-------|------------|-------------|-------------|
| 01 | Stock Finance Report | Single Agent | Gemini | YFinance, Reasoning | Console (streamed) | `python 01_Stock_Finance_Report_Generator.py` |
| 02 | Blog Writer | Sequential (3 agents) | Gemini | 4× Web Search | Console | `python 02_Blog_Writer.py` |
| 03 | Data Analyst | Autonomous | Gemini | inspect, calculate, chart, save | `sales_analysis_report.md`, `monthly_revenue.png` | `python 03_Data_Analyst.py` |
| 04 | Event Management | Sequential (2 agents) | Gemini | Budget, Schedule, Resources, Save | `event_plan.md` | `python 04_Event_Management_Workflow.py` |
| 05 | AI Models Launch News | Single Agent | Groq | OpenRouter, Ollama, Google News, Save | `ai_models_YYYY_MM.md` | `python 05_Ai_Models_Launch_News_Maker.py` |
| 06 | Detective Game | Multi-Agent Team | Groq | CCTV, Door Log, Statements | Console (interactive) | `python Detective_Game.py` |

---

## Output Files

All generated files are saved in the `output/` folder (created automatically when a script runs).

| File | Generated By | Description |
|------|--------------|-------------|
| `event_plan.md` | Script 04 | Final reviewed event plan |
| `sales_analysis_report.md` | Script 03 | Statistical analysis of sales data |
| `monthly_revenue.png` | Script 03 | Revenue chart image |
| `ai_models_YYYY_MM.md` | Script 05 | Monthly AI model launch newsletter |

> 💡 Scripts 01, 02, and 06 stream their output directly to the console and do not save files.

---

## Setup & Installation

### Prerequisites
- Python 3.9 or higher
- `pip` package manager

### 1. Open the project folder
```bash
cd c:\Users\Rohit\Desktop\Agentic-AI-Demonstration
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API keys
Create a `.env` file in the project root with your API keys:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

> Get your keys from:
> - **Google Gemini:** https://makersuite.google.com/app/apikey
> - **Groq:** https://console.groq.com/keys

### 5. Run any script
```bash
python 01_Stock_Finance_Report_Generator.py
python 02_Blog_Writer.py
python 03_Data_Analyst.py
python 04_Event_Management_Workflow.py
python 05_Ai_Models_Launch_News_Maker.py
python Detective_Game.py
```

---

## Notes & Limitations

| Item | Details |
|------|---------|
| **Internet required** | Scripts using web search, YFinance, and Google News need an active internet connection. |
| **API costs** | Gemini and Groq may charge based on token usage. Monitor your usage dashboards. |
| **Sample data** | Script 03 uses `data/sales.csv` — a small demo dataset. Replace it with your own CSV for real analysis. |
| **Output folder** | The `output/` folder is created automatically on first run of scripts that save files. |
| **Environment variables** | Never commit your `.env` file to version control. Keep API keys secret. |

---

## Summary

This project demonstrates **four core agentic AI patterns**:

| Pattern | Example Script | What It Shows |
|---------|---------------|---------------|
| **Single Agent** | 01, 05 | One LLM with tools completes a task end-to-end |
| **Sequential Workflow** | 02, 04 | Output of one agent feeds the next in a pipeline |
| **Autonomous Agent** | 03 | The agent decides which tools to call and in what order |
| **Multi-Agent Team** | 06 | Specialist agents collaborate under a coordinator |

Each script is standalone — pick the one that matches the pattern you want to learn or adapt for your own project.

---

## Connect With Me :)

Built and maintained by **[Mohit Pandey](https://github.com/mohitpandeycs)**

- GitHub — [@mohitpandeycs](https://github.com/mohitpandeycs)
- LinkedIn — [in/mohitpandeycs](https://linkedin.com/in/mohitpandeycs)


