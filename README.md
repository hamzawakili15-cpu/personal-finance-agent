# Personal Finance Agent

A conversational personal finance assistant that runs in the terminal. It uses a LangChain agent with tool calling to add expenses, list saved expenses, and calculate expense totals, while preserving conversation history in SQLite.

## Features

- Add an expense with an amount, category, and description
- View all saved expenses
- Calculate the total for all expenses or for a specific category
- Maintain separate conversations with persistent titles and timestamps
- Restore previous conversations by conversation ID
- Persist agent checkpoints and conversation history in SQLite

## How It Works

The application uses:

- **LangChain** to create the conversational agent and expose Python functions as tools
- **An OpenAI-compatible chat API** to generate responses and select tools
- **SQLite** to store expenses, conversation metadata, and agent checkpoints
- **python-dotenv** to load configuration from a `.env` file

### Architecture

```text
Terminal
   |
   v
main.py
   |
   +--> LangChain agent
   |      |
   |      +--> add_expense
   |      +--> get_expenses
   |      +--> calculate_total
   |
   +--> sqlite3
          |
          +--> finance.db       # Expenses
          +--> chat_memory.sqlite # Conversations and agent checkpoints
```

## Requirements

- Python 3.12 or newer
- Internet access to an OpenAI-compatible chat API
- An API key and base URL for that API
- Windows PowerShell or another terminal

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/hamzawakili15-cpu/personal-finance-agent.git
cd personal-finance-agent
```

### 2. Create and activate a virtual environment

Using Python:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Or, using [uv](https://docs.astral.sh/uv/):

```powershell
uv sync
```

### 3. Configure the environment

Create a `.env` file in the project root:

```dotenv
BASE_URL=https://your-openai-compatible-api.example/v1
FREE_LLM_API_KEY=your-api-key
```

| Variable | Required | Description |
|---|---:|---|
| `BASE_URL` | Yes | Base URL of the OpenAI-compatible API |
| `FREE_LLM_API_KEY` | Yes | API key used to authenticate requests |

The model is currently initialized with the provider name `openai` and the model identifier `auto:default` in `model.py`. Check that these values are supported by your API provider.

## Usage

Start the terminal application from the project root:

```powershell
python main.py
```

On startup, the application creates a new conversation and prints its ID. Example session:

```text
You: I spent $18.50 on lunch today
Agent: Added your $18.50 lunch expense.

You: Show all my expenses
Agent: ...

You: What is my total food spending?
Agent: ...
```

### Terminal Commands

| Command | Description |
|---|---|
| `/new` | Create a new conversation |
| `/list` | List saved conversations |
| `/open ID` | Open an existing conversation using its UUID |
| `exit` or `quit` | Stop the application |

## Expense Examples

The agent will select the appropriate tool when you use natural language:

- `Add a $45.90 expense for groceries: weekly supermarket purchase`
- `Add a $12 expense for transport: bus ticket`
- `Show me all my expenses`
- `What is my total spending?`
- `How much did I spend on groceries?`

The expense tools support these operations:

| Tool | Parameters | Storage |
|---|---|---|
| `add_expense` | `amount`, `category`, `description` | Inserts a row into `expenses` |
| `get_expenses` | None | Lists all expenses, newest first |
| `calculate_total` | Optional `category` | Sums all expenses or one category |

## Data Storage

### `finance.db`

The application automatically creates an `expenses` table:

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER | Auto-incrementing primary key |
| `amount` | REAL | Expense amount |
| `category` | TEXT | Expense category |
| `description` | TEXT | Optional expense description |
| `created_at` | TIMESTAMP | Creation time |

You can inspect the database with SQLite CLI or a SQLite browser.

### `chat_memory.sqlite`

This database stores:

- Conversation metadata in `conversations`
- LangGraph checkpoints and write records used to resume conversations

Database files are created relative to the directory from which the application is launched. For predictable paths, always run the program from the project root.

## Project Structure

```text
personal-finance-agent/
├── main.py                    # Terminal application and LangChain agent loop
├── model.py                   # Chat model configuration
├── tools.py                   # Expense agent tools
├── database.py                # Finance SQLite connection and schema setup
├── conversation_manager.py    # Conversation metadata CRUD
├── finance.db                 # Expense database
├── chat_memory.sqlite         # Conversation and checkpoint database
├── pyproject.toml             # Package metadata and dependencies
├── requirements.txt           # Direct runtime dependencies
├── uv.lock                    # uv dependency lock file
├── .env                       # Local API credentials (gitignored)
├── .gitignore
└── src/
    └── personal_finance_agent/
        └── __init__.py        # Package entry module
```

## Development

Install the project and dependencies in editable mode:

```powershell
uv sync
```

Run the main application directly:

```powershell
python main.py
```

To compile the Python sources and catch syntax errors:

```powershell
python -m compileall main.py model.py tools.py database.py conversation_manager.py
```

No test suite or lint configuration is currently included.

## Troubleshooting

### `ModuleNotFoundError`

Ensure the virtual environment is active and dependencies are installed:

```powershell
python -m pip install -r requirements.txt
```

### API authentication or connection errors

Check that:

- `.env` is in the project root
- `BASE_URL` includes the expected API path
- `FREE_LLM_API_KEY` contains a valid key
- The provider supports `model_provider="openai"` and model `auto:default`

### No expenses are returned

Confirm that:

- The application was started from the project root
- `finance.db` contains an `expenses` table
- Expense values were inserted successfully

The `expenses` table is created automatically during import of `database.py`.

### Conversation was not found

Use `/list` to copy the exact conversation ID, then run:

```text
/open <conversation-id>
```

## Security and Privacy

- Never commit `.env`, API keys, or database files containing private financial data
- `.env` is ignored by Git
- SQLite data is stored locally and is not encrypted by default
- An API provider may process chat prompts and generated tool arguments
- Do not enter sensitive financial account or identity information

## Limitations

- This is a local terminal application, not a web or mobile application
- There is no authentication or multi-user isolation
- Currency formatting is fixed to dollar-style output in tool responses
- The agent's accuracy depends on the configured model and provider
- It does not provide professional financial, tax, or investment advice

## Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Make and test your changes
4. Open a pull request

## License

No license file is currently included. Add a license before publishing or distributing the project if you want to define reuse and redistribution terms.
