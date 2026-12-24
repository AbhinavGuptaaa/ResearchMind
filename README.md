<div align="center">

# ✳ ResearchMind

### Multi-Agent AI Research Assistant

**From questions to knowledge.**

An AI-powered research assistant that searches the web, extracts relevant information, generates structured research reports and critically evaluates their quality.

<br>

[![Live Demo](https://img.shields.io/badge/Launch_ResearchMind-FF652E?style=for-the-badge&logo=streamlit&logoColor=white)](https://getresearchmind.streamlit.app/)
[![GitHub](https://img.shields.io/badge/GitHub-191A1E?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AbhinavGuptaaa/ResearchMind)

<br>

![Python](https://img.shields.io/badge/Python-191A1E?style=for-the-badge&logo=python&logoColor=FF652E)
![LangChain](https://img.shields.io/badge/LangChain-191A1E?style=for-the-badge&logo=langchain&logoColor=FF652E)
![Gemini](https://img.shields.io/badge/Google_Gemini-191A1E?style=for-the-badge&logo=googlegemini&logoColor=FF652E)
![Streamlit](https://img.shields.io/badge/Streamlit-191A1E?style=for-the-badge&logo=streamlit&logoColor=FF652E)
![Tavily](https://img.shields.io/badge/Tavily-191A1E?style=for-the-badge&logoColor=FF652E)

<br>

[Overview](#overview) • [Features](#features) • [Architecture](#system-architecture) • [Installation](#installation) • [Usage](#usage) • [Author](#author)

</div>

---

## Overview

ResearchMind is a multi-agent AI research system built using LangChain, Google Gemini, Tavily and Streamlit.

It automates the process of gathering information, reading web content, synthesizing findings and evaluating research quality through a coordinated four-stage workflow.

Users can enter a research question and receive a structured report alongside supporting research material and constructive AI-generated feedback.

The system combines two specialized AI agents and two LLM chains, each responsible for a distinct stage of the research process.

### Live Application

**[Explore ResearchMind →](https://getresearchmind.streamlit.app/)**

---

## Features

| Feature | Description |
|---|---|
| Intelligent Web Search | Retrieves recent and relevant information using Tavily |
| Automated Web Scraping | Extracts readable website content using BeautifulSoup |
| Multi-Agent Architecture | Coordinates specialized agents and LLM chains |
| Research Report Generation | Produces structured and detailed research reports |
| AI-Powered Evaluation | Reviews generated reports and provides constructive feedback |
| Quality Scoring | Generates a research quality score out of 10 |
| Live Progress Tracking | Displays the execution status of each research stage |
| Research Analytics | Displays word count, execution time and critic score |
| Markdown Export | Downloads generated reports as Markdown files |
| Interactive Interface | Provides a custom dark-themed Streamlit dashboard |
| Session Management | Preserves the latest successful research results |

---

## System Architecture

ResearchMind follows a sequential research workflow where information gathered by the agents is passed to specialized generation and evaluation chains.

```mermaid
flowchart TD

    A["User Research Query"] --> B["Streamlit Interface"]

    B --> C["Search Agent"]
    C --> D["Tavily Search API"]
    D --> E["Search Results"]

    E --> F["Reader Agent"]
    F --> G["BeautifulSoup Scraper"]
    G --> H["Extracted Content"]

    E --> I["Combined Research"]
    H --> I

    I --> J["Writer Chain"]
    J --> K["Generated Research Report"]

    K --> L["Critic Chain"]
    L --> M["Quality Score and Feedback"]

    K --> N["Research Dashboard"]
    M --> N

    N --> O["Download Report"]

    classDef orange fill:#FF652E,stroke:#FF652E,color:#101113,stroke-width:2px
    classDef dark fill:#191A1E,stroke:#FF652E,color:#FFFFFF,stroke-width:2px
    classDef neutral fill:#25262A,stroke:#555555,color:#FFFFFF

    class A,B,N,O orange
    class C,F,J,L dark
    class D,E,G,H,I,K,M neutral
```

---

## Research Workflow

### 01 — Search Agent

The Search Agent gathers relevant information from the internet using the Tavily Search API.

**Responsibilities**

- Perform web searches based on the research topic.
- Retrieve relevant web resources.
- Collect titles, URLs and content snippets.
- Prepare research material for further analysis.

**Tools and technologies**

`LangChain` `Tavily API` `Google Gemini`

---

### 02 — Reader Agent

The Reader Agent analyzes search results and selects a relevant resource for deeper reading.

**Responsibilities**

- Identify a relevant URL from the search results.
- Retrieve HTML content.
- Remove scripts, styles and unnecessary navigation elements.
- Extract readable text.
- Produce detailed research notes.

**Tools and technologies**

`BeautifulSoup4` `Requests` `LangChain` `Google Gemini`

---

### 03 — Writer Chain

The Writer Chain combines the search results and extracted content to generate a structured research report.

The generated report is organized into the following sections.

- Introduction
- Key Findings
- Detailed Analysis
- Conclusion
- Available Sources

**LangChain Implementation**

```python
writer_chain = writer_prompt | llm | StrOutputParser()
```

**Tools and technologies**

`ChatPromptTemplate` `Google Gemini` `StrOutputParser`

---

### 04 — Critic Chain

The Critic Chain evaluates the generated research report and provides constructive feedback.

The evaluation includes:

- Quality score out of 10
- Strengths
- Areas for improvement
- One-line verdict

**LangChain Implementation**

```python
critic_chain = critic_prompt | llm | StrOutputParser()
```

The evaluation helps users identify potential weaknesses and opportunities to improve the generated research.

---

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Generative AI | Google Gemini |
| AI Framework | LangChain |
| Model | Gemini 3.5 Flash Lite |
| Agent Creation | LangChain create_agent |
| Web Search | Tavily API |
| Web Scraping | BeautifulSoup4 |
| HTTP Requests | Requests |
| Prompt Engineering | ChatPromptTemplate |
| Output Parsing | StrOutputParser |
| Frontend | Streamlit |
| UI Styling | Custom CSS |
| Environment Management | Python Dotenv |
| Version Control | Git and GitHub |
| Deployment | Streamlit Community Cloud |

---

## Project Structure

```text
ResearchMind/
│
├── app.py
├── agents.py
├── tools.py
├── pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface, live progress tracking and research orchestration |
| `agents.py` | LLM configuration, AI agents, writer and critic chains |
| `tools.py` | Web search and web scraping tools |
| `pipeline.py` | Terminal-based research pipeline |
| `requirements.txt` | Project dependencies |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `README.md` | Project documentation |

---

## Installation

### Prerequisites

- Python 3.12 recommended
- Git
- Google Gemini API key
- Tavily API key

### 1. Clone the repository

```bash
git clone https://github.com/AbhinavGuptaaa/ResearchMind.git
```

```bash
cd ResearchMind
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the virtual environment.

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Alternatively, using uv:

```bash
uv venv
uv pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory.

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Generate your API keys using the following platforms.

| API | Platform |
|---|---|
| Google Gemini | [Google AI Studio](https://aistudio.google.com/apikey) |
| Tavily | [Tavily Dashboard](https://app.tavily.com/) |

> [!IMPORTANT]
> Never commit your `.env` file or API credentials to GitHub.

---

## Usage

### Run the Streamlit application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

```text
http://localhost:8501
```

### Run the terminal application

```bash
python pipeline.py
```

Enter a research topic when prompted.

### Use the pipeline programmatically

```python
from pipeline import run_research_pipeline

result = run_research_pipeline(
    "How are AI agents transforming software development?"
)

print(result["report"])
print(result["feedback"])
```

The pipeline returns a dictionary containing the following information.

| Key | Output |
|---|---|
| `search_results` | Search Agent response |
| `scraped_content` | Reader Agent response |
| `report` | Generated research report |
| `feedback` | Critic evaluation |

---

## Example Research Topics

Try exploring any of the following questions.

- How are AI agents transforming software engineering?
- What is the impact of generative AI on education in India?
- What are the latest advancements in quantum computing?
- How does retrieval-augmented generation improve LLM applications?
- What limits rooftop solar adoption in India?
- What has Chandrayaan-3 revealed about the Moon?

---

## Research Dashboard

The application organizes research results into four dedicated tabs.

| Tab | Content |
|---|---|
| Report | Complete structured research report |
| Critique | AI-generated evaluation and recommendations |
| Search Results | Information retrieved by the Search Agent |
| Reader Notes | Detailed content gathered by the Reader Agent |

Additional dashboard information includes:

- Total word count
- Research execution time
- Critic quality score
- Pipeline completion status
- Downloadable Markdown report

---

## Core AI Concepts

ResearchMind demonstrates the practical implementation of several Generative AI concepts.

- Large Language Models
- Multi-Agent Systems
- Agent Orchestration
- Tool Calling
- Custom LangChain Tools
- Prompt Engineering
- LangChain Expression Language (LCEL)
- Sequential Workflows
- Output Parsing
- Web-Based Information Retrieval
- Automated Report Generation
- LLM-Based Evaluation
- State Management

---

## Deployment

ResearchMind is deployed on Streamlit Community Cloud.

### Deploy your own instance

1. Fork this repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Create a new application.
4. Select your GitHub repository.
5. Set the main file path to `app.py`.
6. Open Advanced Settings.
7. Configure your API secrets.

```toml
GOOGLE_API_KEY = "your_google_api_key"
TAVILY_API_KEY = "your_tavily_api_key"
```

8. Save the settings and deploy the application.

---

## Current Limitations

- Research quality depends on the availability and relevance of web sources.
- The search tool retrieves up to five results per search call.
- The scraping tool extracts up to 3,000 characters per page.
- JavaScript-heavy websites may return incomplete content.
- API usage is subject to provider quotas and rate limits.
- The critic evaluates the generated report without independently verifying its factual claims.

Users should verify important information against original sources before relying on generated reports.

---

## Future Enhancements

- [ ] Multi-source parallel web scraping
- [ ] PDF and DOCX report export
- [ ] Research history and persistent storage
- [ ] Automated citation verification
- [ ] Follow-up research conversations
- [ ] User authentication
- [ ] Interactive research visualizations
- [ ] Vector database integration
- [ ] RAG-based research memory
- [ ] Automated report refinement using critic feedback
- [ ] Configurable research depth
- [ ] API usage monitoring and rate limiting

---

## Contributing

Contributions, suggestions and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a pull request.

---

## Author

<div align="center">

### Abhinav Gupta

Computer Science Engineering  
SRM Institute of Science and Technology

[![GitHub](https://img.shields.io/badge/Abhinav_Gupta-FF652E?style=for-the-badge&logo=github&logoColor=white)](https://github.com/AbhinavGuptaaa)

</div>

---

<div align="center">

### ✳ ResearchMind

**From questions to knowledge.**

Built with Python, LangChain, Gemini and Streamlit.

If you find this project useful, consider giving it a star.

[Live Application](https://getresearchmind.streamlit.app/) • [GitHub Repository](https://github.com/AbhinavGuptaaa/ResearchMind) • [Report an Issue](https://github.com/AbhinavGuptaaa/ResearchMind/issues)

</div>