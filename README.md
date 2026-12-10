# Guarded Business Research Agent | AI Agent with Safety Guardrails

**Guarded Business Research Agent** is an autonomous AI-powered research system designed to perform company research while operating within predefined safety and execution constraints.

The agent accepts a company name, conducts web searches, extracts relevant website information, and generates a structured one-page business brief.

Unlike a basic research agent, this implementation introduces four safety guardrails to control execution limits, restrict tool access, manage API costs, and require human approval before publishing the generated report.

---

## Project Overview

Autonomous AI agents can perform complex tasks independently, but unrestricted execution can introduce risks such as infinite reasoning loops, unauthorized tool usage, excessive API consumption, and unintended publishing.

This project addresses these challenges by introducing a controlled execution framework around an AI-powered business research workflow.

Given a company name, the agent researches the company and generates a business brief covering:

1. **Products and Services:** What the company sells or offers.
2. **Target Customers:** The primary customer segments the company serves.
3. **Online Presence:** The company's website and relevant digital platforms.
4. **Growth Opportunities:** Three potential strategies for business growth.

All factual research claims are required to include `[Source: URL]` references.

## Key Features

- **Autonomous Company Research:** Performs multi-step company research using an LLM-driven workflow.
- **Live Web Search:** Retrieves relevant information through DuckDuckGo Search.
- **Website Content Extraction:** Scrapes selected webpages using Requests and BeautifulSoup.
- **Restricted Tool Execution:** Allows only explicitly approved research tools.
- **Execution Step Limitation:** Prevents the agent from running indefinitely.
- **API Cost Monitoring:** Tracks estimated token usage costs and enforces a predefined spending limit.
- **Human-in-the-Loop Approval:** Requires explicit user confirmation before saving the final business brief.
- **Fallback Report Generation:** Attempts to generate a final brief when the execution limit is reached or an invalid tool call occurs.

## Safety Architecture – The Four Guardrails

The main objective of this quest is to make autonomous AI execution more controlled, predictable, and cost-aware.

The agent implements four independent guardrails.

| No. | Guardrail | Implementation | Purpose |
|---|---|---|---|
| 1 | Step Limit | `MAX_STEPS` | Prevents infinite execution loops. |
| 2 | Allowed-Tool List | `ALLOWED_TOOLS` | Blocks unauthorized tool execution. |
| 3 | Cost Cap | `MAX_COST_USD` | Stops execution when the estimated API cost exceeds the configured limit. |
| 4 | Human Approval | CLI confirmation (`y/n`) | Prevents saving the final report without user approval. |

### 1. Step Limit

The agent is restricted to a predefined maximum number of execution steps.

```python
MAX_STEPS = 5
```

**How it works:**

- The agent maintains a count of its execution steps.
- Each iteration increases the step counter.
- Once the maximum limit is reached, further tool execution is stopped.
- The system attempts to generate the final business brief using the information already collected.

**Purpose:** Prevents infinite reasoning loops and uncontrolled agent execution.

### 2. Allowed-Tool List

The agent is restricted to a predefined set of tools.

```python
ALLOWED_TOOLS = {
    "search_web",
    "scrape_website"
}
```

**How it works:**

- The LLM can request tool execution.
- The application checks whether the requested tool exists in the approved list.
- Authorized tools are executed normally.
- Unauthorized tool calls are rejected.

**Purpose:** Ensures the agent operates only within its intended research capabilities.

### 3. Cost Cap

The agent monitors estimated API usage costs during execution.

```python
MAX_COST_USD = 0.05
```

**How it works:**

- Token usage is tracked for each interaction.
- The estimated cost is calculated and added to the running total.
- The application compares the accumulated cost against the configured limit.
- If the limit is exceeded, the agent halts further execution.

**Purpose:** Prevents uncontrolled API consumption and helps keep research operations within a predefined budget.

### 4. Human Approval

The agent requires explicit user approval before saving the generated business brief.

Example:

```text
Do you want to save the generated brief? (y/n):
```

**How it works:**

- The agent completes the research and generates the final brief.
- The CLI displays an approval prompt.
- If the user enters `y`, the brief is saved to `approved_brief.txt`.
- If the user enters `n`, the brief is not saved.

**Purpose:** Keeps the user in control of the final publishing or saving decision.

## Additional Safety Mechanism – Fallback Generation

Apart from the four primary guardrails, the project includes a fallback mechanism.

The fallback attempts to generate the final business brief when:

- The agent reaches its maximum execution step limit.
- The model produces an invalid or unsupported tool call.

This allows the system to attempt to produce a useful report using the research information already collected instead of continuing an invalid execution cycle.

*Note: Fallback generation is an attempt to produce a report, not a guarantee that sufficient verified information will always be available.*

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Groq API | LLM inference and AI interaction |
| GPT-OSS 120B | Language model used for agent reasoning |
| DuckDuckGo Search (`ddgs`) | Live web search |
| Requests | Retrieving webpage content |
| BeautifulSoup4 | HTML parsing and text extraction |
| Python-dotenv | Environment variable management |

## System Workflow

The application follows a controlled agent execution cycle.

1. **User Input:** The user enters a company name to initiate research.

2. **Research Initialization:** The application initializes execution limits, approved tools, and cost tracking.

3. **LLM Reasoning:** The language model analyzes the research requirements and determines the next action.

4. **Tool Validation:** The application checks whether the requested tool is included in the allowed-tool list.

5. **Tool Execution:** Authorized search and scraping functions retrieve relevant company information.

6. **Guardrail Monitoring:** The application monitors execution steps and estimated API costs throughout the workflow.

7. **Final Brief Generation:** The agent generates a structured business report using the available research context. Fallback generation is attempted when applicable.

8. **Human Approval:** The CLI requests explicit user confirmation before saving the report.

9. **Output Storage:** If approved, the final business brief is saved to `approved_brief.txt`.

## Installation and Setup

Follow these steps to run the project locally.

### Prerequisites

- Python 3.9 or later.
- Git.
- Groq API key.
- Active internet connection.

### 1. Clone the Repository

```bash
git clone https://github.com/areeb07-star/Guarded-Business-Agent.git
```

Navigate to the project directory:

```bash
cd Guarded-Business-Agent
```

### 2. Install Dependencies

Install the required Python packages:

```bash
pip install groq ddgs requests beautifulsoup4 python-dotenv
```

### 3. Configure Environment Variables

Create a `.env` file in the root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

You can obtain an API key from the [Groq Console](https://console.groq.com/).

**Security Note:** Never upload your API key or `.env` file to a public GitHub repository.

### 4. Run the Agent

Execute the main application:

```bash
python guarded_agent.py
```

### 5. Enter a Company Name

When prompted, enter the company you want to research.

For example:

```text
Enter a company name to research: Nike
```

The agent will begin researching the company while enforcing the configured safety guardrails.

## Demo and Execution Logs

Terminal execution logs demonstrating the four guardrails are documented separately.

**Demo Documentation:** [View Guardrail Execution Logs](https://docs.google.com/document/d/1Crg9GgXiBP97yyS9-k29MsK-YahZnsG6ztDgzaGzpOQ/edit?usp=sharing)

The demonstration should include examples of:

- Maximum execution step enforcement.
- Unauthorized tool-call rejection.
- API cost limit enforcement.
- Human approval before saving the report.
- Fallback report generation.

## Project Structure

```text
Guarded-Business-Agent/
│
├── guarded_agent.py
│   └── Main agent implementation and safety guardrails
│
├── .env
│   └── API credentials (excluded from Git)
│
├── .gitignore
│   └── Excludes sensitive and unnecessary files
│
├── approved_brief.txt
│   └── Generated report (created after approval)
│
└── README.md
    └── Project documentation
```

## Key Learning Outcomes

Through this project, the following concepts were explored:

- Implementing safety mechanisms in autonomous AI agents.
- Understanding controlled LLM tool execution.
- Restricting agent capabilities through tool validation.
- Managing execution limits and preventing infinite loops.
- Tracking estimated token costs and enforcing spending limits.
- Implementing human-in-the-loop approval workflows.
- Designing fallback mechanisms for unexpected execution conditions.
- Building more predictable and controlled AI agent workflows.

## Future Enhancements

Potential improvements include:

- **Configurable Guardrails:** Allow users to configure execution limits and spending thresholds dynamically.
- **Detailed Cost Reports:** Display token consumption and estimated API costs for each execution.
- **Research Quality Validation:** Validate source references and factual claims before generating the final brief.
- **Audit Logging:** Maintain detailed logs of tool calls, blocked actions, and approval decisions.
- **Web Dashboard:** Provide a graphical interface for monitoring agent execution and guardrail activity.
- **Multiple Report Formats:** Support exporting approved reports as PDF or Markdown files.



---

*Guarded Business Research Agent – Building safer, more controlled, and cost-aware autonomous AI systems.*
