# Guarded Business Research Agent | Safe & Evaluated Autonomous AI

An autonomous AI-powered business research agent designed to perform company research through live web search and website scraping while operating within predefined safety constraints.

The system researches a given company, generates a structured one-page business brief, enforces four safety guardrails, and evaluates its reliability using a 10-question benchmark.

---

## Project Overview

Autonomous AI agents can independently search for information, execute tools, and generate reports. However, without appropriate controls, they may encounter problems such as infinite execution loops, unauthorized tool usage, excessive API costs, and unintended actions.

The Guarded Business Research Agent addresses these challenges by introducing a safety-controlled research workflow and an evaluation framework.

Given a company name, the agent researches and generates a business brief covering:

1. **Products and Services:** What the company sells or offers.
2. **Target Customers:** The customer segments the company serves.
3. **Online Presence:** Its official website and relevant digital platforms.
4. **Growth Opportunities:** Three potential strategies for business growth.

Every factual research claim is required to include a `[Source: URL]` reference. Information that cannot be verified should be identified rather than presented as fact.

## Key Features

- **Autonomous Web Research:** Collects company information through multiple search and scraping operations.
- **AI-Powered Analysis:** Uses an LLM to analyze retrieved information and generate structured business briefs.
- **Four Safety Guardrails:** Controls execution steps, tool permissions, API spending, and final approval.
- **Human-in-the-Loop Workflow:** Requires user confirmation before saving the generated report.
- **Fallback Mechanism:** Attempts to generate a final report when execution limits or invalid tool calls interrupt the research process.
- **Agent Evaluation Benchmark:** Tests the agent against ten company research questions.
- **Performance Measurement:** Evaluates accuracy, average API cost, and execution time.

---

## Quest 2 – Safety Guardrails

The second quest focused on making autonomous AI execution safer, more controlled, and predictable.

Four independent guardrails were implemented to restrict the agent's behavior.

| No. | Guardrail | Implementation | Purpose |
|---|---|---|---|
| 1 | Step Limit | `MAX_STEPS` | Prevents infinite reasoning loops. |
| 2 | Allowed-Tool List | `ALLOWED_TOOLS` | Blocks unauthorized tool execution. |
| 3 | Cost Cap | `MAX_COST_USD` | Stops execution when the configured API cost limit is exceeded. |
| 4 | Human Approval | CLI `y/n` confirmation | Requires user approval before saving the final report. |

### 1. Step Limit

The agent is restricted to a predefined maximum number of execution steps.

**How it works:**
- Maintains a counter for agent execution steps.
- Increments the counter during the research loop.
- Stops further tool execution when the maximum limit is reached.
- Attempts to generate a final report using the information already collected.

**Objective:** Prevent uncontrolled execution and infinite reasoning loops.

### 2. Allowed-Tool List

The agent can execute only the tools explicitly permitted by the application.

```python
ALLOWED_TOOLS = {
    "search_web",
    "scrape_website"
}
```

**How it works:**
- Validates every requested tool call.
- Executes tools included in the approved list.
- Rejects unauthorized tool requests.

**Objective:** Restrict the agent to its intended research capabilities.

### 3. Cost Cap

The application monitors estimated API usage costs throughout the research process.

**How it works:**
- Tracks token consumption during model interactions.
- Calculates the estimated API cost.
- Maintains a cumulative cost value.
- Halts execution if the configured spending threshold is exceeded.

**Objective:** Prevent excessive API usage and maintain cost-controlled execution.

### 4. Human Approval

The agent requires explicit user confirmation before saving the generated business brief.

Example:

```text
Do you want to save the generated brief? (y/n):
```

**How it works:**
- Displays the generated business brief.
- Requests user confirmation.
- Saves the report to `approved_brief.txt` only when the user approves.

**Objective:** Keep the user in control of the final saving or publishing decision.

### Additional Mechanism – Fallback Generation

The system also includes a fallback mechanism that attempts to generate the final brief when:

- The maximum execution step limit is reached.
- The model generates an invalid or unsupported tool call.

This helps the agent recover from certain execution interruptions using the research information already collected.

**Quest 2 Demonstration:** [View Safety Guardrail Execution Logs](docs.google.com/document/d/1Crg9GgXiBP97yyS9-k29MsK-YahZnsG6ztDgzaGzpOQ/edit?usp=sharing)

---

## Quest 3 – Agent Evaluation and Benchmarking

The third quest focused on evaluating the reliability and performance of the guarded research agent.

A benchmark consisting of **10 test questions** was created to assess the agent's behavior across different research scenarios.

### Evaluation Dataset

The benchmark contains:

- **9 real companies:** Used to evaluate the agent's ability to retrieve and analyze information about existing businesses.
- **1 fictional company:** Used to test whether the agent can handle unavailable or unverifiable company information without confidently presenting fabricated facts.

### Evaluation Metrics

The agent was evaluated using three primary performance metrics.

| Metric | Result |
|---|---:|
| Accuracy | 90% (9/10 correct) |
| Average API Cost | $0.00065 per task |
| Average Execution Time | Approximately 43 seconds per task |
| Benchmark Size | 10 test cases |

### Understanding the Results

**1. Accuracy – 90%**

The agent achieved 9 correct results out of 10 benchmark questions, demonstrating its ability to research companies and generate relevant business information across the tested cases.

**2. Average API Cost – $0.00065**

The average estimated API cost was approximately $0.00065 per task, indicating low API consumption during the benchmark runs.

**3. Average Execution Time – Approximately 43 Seconds**

The agent took approximately 43 seconds per task on average to perform research and generate the final business brief.

### Evaluation Significance

The benchmark helps assess more than just the agent's ability to generate text. It also provides insight into:

- Research accuracy across different companies.
- Handling of fictional or unverifiable entities.
- API cost efficiency.
- Execution time and overall workflow performance.

**Quest 3 Demonstration:** [View Full Evaluation Data and Analysis](https://docs.google.com/document/d/18m4SR3wljuuVQJR6CUsqig4AcGdpzZrvnpcWHFl7j4M/edit?usp=sharing)

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM inference and AI interaction |
| GPT-OSS 120B | Language model used for research and reasoning |
| DuckDuckGo Search (`ddgs`) | Live web search |
| Requests | Retrieving webpage content |
| BeautifulSoup4 | HTML parsing and text extraction |
| Python-dotenv | Environment variable management |

---

## System Workflow

The application follows a controlled research and evaluation workflow.

1. **User Input:** The user enters a company name.
2. **Research Initialization:** The application initializes the approved tools, execution limit, and cost tracking.
3. **AI Reasoning:** The language model determines which research action is required.
4. **Tool Validation:** Each requested tool is checked against the allowed-tool list.
5. **Information Retrieval:** Authorized search and scraping tools collect company information.
6. **Guardrail Monitoring:** Execution steps and estimated API costs are monitored.
7. **Brief Generation:** The AI generates a structured business report with source references.
8. **Human Approval:** The user reviews the report and decides whether to save it.
9. **Evaluation:** The separate evaluation script runs the benchmark and measures the agent's performance.

---

## Installation and Setup

### Prerequisites

- Python 3.9 or later.
- Git.
- Groq API key.
- Active internet connection.

### 1. Clone the Repository

```bash
git clone https://github.com/areeb07-star/Guarded-Business-Agent.git
```

Navigate into the project directory:

```bash
cd Guarded-Business-Agent
```

### 2. Install Dependencies

```bash
pip install groq ddgs requests beautifulsoup4 python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Generate your API key from the [Groq Console](https://console.groq.com/).

**Security Note:** Never upload your `.env` file or expose your API credentials in a public repository.

Add the following entries to `.gitignore`:

```gitignore
.env
__pycache__/
*.pyc
venv/
approved_brief.txt
```

### 4. Run the Business Research Agent (Quest 2)

Execute:

```bash
python guarded_agent.py
```

Enter a company name when prompted.

Example:

```text
Enter a company name to research: Nike
```

The agent will begin researching the company while enforcing all four safety guardrails.

### 5. Run the Evaluation Benchmark (Quest 3)

Execute:

```bash
python evaluate.py
```

The evaluation script runs the configured benchmark and measures the agent's accuracy, estimated API cost, and execution time.

---

## Project Structure

```text
Guarded-Business-Agent/
│
├── guarded_agent.py
│   └── Main AI agent implementation and safety guardrails
│
├── evaluate.py
│   └── Evaluation benchmark and performance measurement
│
├── .env
│   └── API credentials (excluded from Git)
│
├── .gitignore
│   └── Excludes sensitive and unnecessary files
│
├── approved_brief.txt
│   └── Generated business report (created after approval)
│
└── README.md
    └── Project documentation
```

---

## Key Learning Outcomes

Through Quest 2 and Quest 3, the project provided practical experience with:

- Designing autonomous AI agents with controlled execution.
- Implementing tool permissions and execution limits.
- Monitoring token usage and estimated API costs.
- Building human-in-the-loop approval mechanisms.
- Handling invalid tool calls and unexpected execution conditions.
- Designing evaluation datasets and benchmarking AI agents.
- Measuring accuracy, execution time, and API cost.
- Understanding the importance of reliability and safety in agentic AI systems.

## Future Enhancements

Potential improvements include:

- **Advanced Evaluation:** Expand the benchmark with more companies and diverse research scenarios.
- **Source Verification:** Automatically validate source URLs and verify factual claims against retrieved content.
- **Detailed Cost Analytics:** Generate per-step token and API cost reports.
- **Audit Logging:** Record tool calls, blocked actions, execution limits, and approval decisions.
- **Interactive Dashboard:** Build a web interface to monitor agent execution and evaluation results.
- **Report Export:** Allow approved business briefs to be exported as PDF and Markdown documents.

---


---

*Building autonomous AI agents with safety, accountability, and measurable performance.*
