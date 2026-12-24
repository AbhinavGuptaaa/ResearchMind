[![ResearchMind — Multi-agent research assistant. From a question to a reviewed report.](assets/researchmind.svg)](https://getresearchmind.streamlit.app/)

<p align="center">
  <a href="https://getresearchmind.streamlit.app/"><img alt="Launch ResearchMind" src="https://img.shields.io/badge/Launch_ResearchMind-FF652E?style=for-the-badge&amp;logo=streamlit&amp;logoColor=white"></a>
  <a href="#quickstart"><img alt="Run locally" src="https://img.shields.io/badge/Run_locally-222328?style=for-the-badge&amp;logo=python&amp;logoColor=FF652E"></a>
  <a href="#how-it-works"><img alt="How it works" src="https://img.shields.io/badge/How_it_works-222328?style=for-the-badge"></a>
</p>

**ResearchMind** turns a question into a Markdown report you can inspect, critique and download. Two LangChain agents gather material from the web. Two Gemini chains draft the report and review it. The search results and reader notes stay alongside the draft so you can trace a claim back to the material behind it.

## Try a research question

> **What limits rooftop solar adoption in India?**

Open the [live app](https://getresearchmind.streamlit.app/), select **Clean energy** and press **Start research**. The orange ring follows the active stage. A checkmark appears as each stage finishes.

| Tab | What to look for |
| --- | --- |
| **Report** | An introduction, at least three requested findings, a conclusion and any source URLs carried through to the draft. |
| **Critique** | A score out of 10, strengths, suggested improvements and a one-line verdict. |
| **Search results** | The search agent’s response, including links it retained from Tavily. |
| **Reader notes** | A closer look at the page selected by the reader agent. |

For example, if the report identifies upfront cost as the biggest barrier, check whether the selected page compares costs with other barriers. A source that mentions cost alone cannot establish that ranking.

**Download report** saves the draft as `research.md`. The critique and working notes stay in the app.

## How it works

```mermaid
flowchart TD
    Q["Research question"] --> S["01 · Search agent"]
    S -->|"Search results"| R["02 · Reader agent"]
    S -->|"Search results"| W["03 · Writer chain"]
    R -->|"Reader notes"| W
    W --> D["Markdown report"]
    D --> C["04 · Critic chain"]
    C --> F["Score and feedback"]
    classDef stage fill:#191A1E,stroke:#FF652E,color:#FFF7EB,stroke-width:2px
    classDef output fill:#FF652E,stroke:#FF652E,color:#101113
    class S,R,W,C stage
    class D,F output
```

The two agents can call tools. The two chains follow fixed prompts. All four stages share the Gemini model configured in [agents.py](agents.py).

- **Search** uses Tavily through `web_search`. Each call returns up to five results with titles, URLs and snippets capped at 300 characters each.
- **Read** asks the reader to select one relevant URL. The `scrape_url` tool uses Requests and BeautifulSoup to remove scripts, styles, navigation and footers, then returns up to 3,000 characters of page text.
- **Write** combines the search response and reader notes. LangChain passes the material through a prompt template, Gemini and a string output parser.
- **Review** sends the draft to the critic. Its feedback appears separately so you can decide what to revise.

> [!IMPORTANT]
> The critic sees the report alone. Its score reflects the model’s assessment of the draft, not independent fact-checking. Open the original sources before citing a claim. Pages that rely on JavaScript may yield incomplete notes.

## Quickstart

Use Python 3.12 for the setup below. You’ll need a [Gemini API key](https://aistudio.google.com/apikey) and a [Tavily API key](https://app.tavily.com/).

### 1. Install the project

```bash
git clone https://github.com/AbhinavGuptaaa/ResearchMind.git
cd ResearchMind
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, create the environment with `py -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`.

### 2. Configure your keys

Create a local `.env` file alongside `app.py`. Replace both placeholders and keep this file out of Git.

```dotenv
GOOGLE_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

### 3. Run the app

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal. The browser interface displays stage progress, elapsed time, word count and the critic’s score when available.

<details>
<summary><strong>Use the terminal or call the pipeline from Python</strong></summary>

Run the interactive command and enter a topic when prompted.

```bash
python pipeline.py
```

To use the results in another script, call the pipeline directly.

```python
from pipeline import run_research_pipeline

result = run_research_pipeline("How do AI agents improve software testing?")
print(result["report"])
print(result["feedback"])
```

The returned dictionary also contains `search_results` and `scraped_content`. The terminal pipeline prints intermediate output and passes the first 800 characters of the search response to the reader. The Streamlit app passes the full response, so the two interfaces can select different pages.

</details>

## Project structure

| File | Responsibility |
| --- | --- |
| [app.py](app.py) | Streamlit interface, live stage updates, session state and Markdown export |
| [pipeline.py](pipeline.py) | Terminal workflow and the callable `run_research_pipeline()` function |
| [agents.py](agents.py) | Gemini configuration, agent builders, writing prompt and review prompt |
| [tools.py](tools.py) | Tavily search and HTML text extraction |
| [requirements.txt](requirements.txt) | Python dependencies for local runs and deployment |

## Deploy your own instance

On [Streamlit Community Cloud](https://share.streamlit.io/), select your repository and branch, then set the entry point to `app.py`. In **Advanced settings → Secrets**, enter the keys in TOML format.

```toml
GOOGLE_API_KEY = "your_gemini_api_key"
TAVILY_API_KEY = "your_tavily_api_key"
```

Keep `.env` and `.streamlit/secrets.toml` out of version control. Each research run uses the configured accounts’ API quotas. Before opening an instance to untrusted users, add usage limits and restrict the scraper to permitted public destinations, including redirects.

---

Built by [**Abhinav Gupta**](https://github.com/AbhinavGuptaaa) · [Live app](https://getresearchmind.streamlit.app/) · [Report an issue](https://github.com/AbhinavGuptaaa/ResearchMind/issues)
