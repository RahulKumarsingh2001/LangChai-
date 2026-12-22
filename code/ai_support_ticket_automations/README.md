# AI Support Ticket Automation

A small, educational Python application that uses LangChain and an OpenAI chat model to analyze customer-support tickets, recommend a next step, and draft a customer-facing reply. It reads tickets from a JSON file and writes structured results to another JSON file.

> **Project status:** This is a local learning/demo project, not a production support platform. It does not connect to a help-desk system, send replies, issue refunds, or perform other real-world support actions.

## What it does

For each ticket, the workflow:

1. **Triages** the request into a category, priority, and language.
2. **Routes** it to a category-specific analysis chain.
3. **Extracts** relevant case details into a typed structure.
4. **Recommends** a resolution type, next action, and whether a human is needed.
5. **Drafts** a concise response that is intended to follow the resolution decision.
6. **Saves** successful results as JSON.

The supported ticket categories are `billing`, `technical`, `account`, `cancellation_refund`, `order_delivery`, and `general`. Priorities are `low`, `medium`, `high`, and `critical`. Resolution types are `self_service`, `resolve`, `escalate`, and `request_information`.

## Highlights

- Multi-stage workflow composed from LangChain runnables.
- Category-based routing with a fallback to general case analysis.
- Pydantic schemas for triage, case analysis, resolution decisions, and final results.
- Prompt templates stored as separate text files for easier iteration.
- Per-ticket error handling: a failed ticket is reported and the run continues with the remaining tickets.
- Configurable OpenAI model name through an environment variable.

## Workflow

```text
JSON ticket
    ↓
Triage: category, priority, language
    ↓
Category router
    ↓
Specialized case analysis
    ↓
Resolution recommendation
    ↓
Customer reply draft
    ↓
Structured JSON result
```

The response-writing stage receives the earlier resolution recommendation. The application is designed to keep the decision and the customer-facing wording as separate steps; generated output still needs human review.

## Tech stack

- Python 3.10 or later
- LangChain and LangChain Core
- `langchain-openai` (`ChatOpenAI`)
- Pydantic
- `python-dotenv`
- JSON files for sample input and generated output

## Getting started

### Prerequisites

- Python 3.10+
- An OpenAI API key with access to the model you configure

### 1. Create and activate a virtual environment

From the project root:

```bash
python -m venv .venv
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Configure the model

Copy `.env.example` to `.env`, then replace the example value with your own API key:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

Keep `.env` private and do not commit real API keys. The application defaults to `gpt-4o-mini` if `OPENAI_MODEL` is not set. Model availability and API usage are subject to your OpenAI account; API calls may incur charges.

### 4. Run the application

```bash
python app.py
```

The application reads `data/support_tickets.json`, prints progress in the terminal, and writes successful results to:

```text
data/output/support_ticket_results.json
```

The output file is rewritten each time the application runs. Save a copy first if you need to keep results from an earlier run.

## Input format

`data/support_tickets.json` must contain a non-empty JSON array. Each ticket should include `ticket_id`, `customer_name`, and `ticket`:

```json
[
  {
    "ticket_id": "TKT-1001",
    "customer_name": "Alex Morgan",
    "ticket": "I was charged twice for my subscription."
  }
]
```

The repository includes 10 sample tickets covering billing, technical, account, cancellation/refund, order/delivery, and general requests. Replace or extend these examples to experiment with the workflow.

## Output format

Each successfully processed ticket is saved with these fields:

| Field | Description |
|---|---|
| `ticket_id` | Ticket identifier from the input |
| `customer_name` | Customer name from the input |
| `category` | Predicted ticket category |
| `priority` | Predicted urgency level |
| `language` | Detected ticket language |
| `case_summary` | JSON-encoded, category-specific analysis |
| `resolution_type` | Suggested resolution path |
| `recommended_action` | Suggested next action |
| `requires_human` | Whether the model recommends human handling |
| `resolution_reason` | Explanation for the recommendation |
| `response` | Draft customer-facing reply |

LLM results can be incomplete or incorrect. A generated response may state an action as though it has already happened, even though this application does not carry out that action. Review every recommendation and reply before using it.

## Project structure

```text
ai_support_ticket_automations/
├── app.py                              # Command-line entry point and file I/O
├── requirements.txt                    # Python dependencies
├── .env.example                        # Environment variable template
├── data/
│   ├── support_tickets.json             # Sample input tickets
│   └── output/
│       └── support_ticket_results.json  # Example/generated results
├── prompts/
│   ├── classification_prompt.txt        # Triage instructions
│   ├── case_analysis_prompt.txt         # Shared case-analysis instructions
│   ├── resolution_prompt.txt            # Resolution recommendation instructions
│   └── response_prompt.txt              # Reply-writing instructions
└── src/
    ├── llm.py                           # OpenAI chat model setup
    ├── schemas.py                       # Pydantic output models
    ├── chains.py                        # Prompt chains and category router
    └── workflow.py                      # End-to-end ticket processing
```

## Learning path

A useful order for exploring the code is:

1. `data/support_tickets.json` — review the input shape.
2. `src/schemas.py` — see the structured outputs expected at each stage.
3. The files in `prompts/` — understand the instructions given to the model.
4. `src/chains.py` — see how prompts, structured outputs, and routing are composed.
5. `src/workflow.py` — follow a ticket through the stages.
6. `app.py` and `data/output/support_ticket_results.json` — run the example and inspect the saved output.

To add a category, update the category schema, category-specific analysis schema and focus fields, router, and prompts as needed.

## Responsible use and limitations

- Ticket text is sent to OpenAI as part of model requests. Use synthetic or non-sensitive data unless you have reviewed the privacy, security, and data-handling requirements that apply to your use case.
- Treat classification, analysis, recommendations, and replies as model-generated suggestions—not verified facts or completed actions.
- Keep a human in the loop before contacting customers, changing accounts, processing refunds, or making other consequential decisions.
- This project is a sequential local demo. It has no help-desk integration, database, web interface, authentication, automated reply delivery, evaluation suite, or production monitoring.
- The included sample records and generated results are examples, not evidence of production performance.

## License

No license file is included in the provided project. Add a license that matches your intended use before distributing or accepting contributions to the repository.
