# AskSheet Chatbot

## Description
AskSheet Chatbot is a Streamlit-based web application that allows users to upload CSV or Excel spreadsheet files and interact with their data through natural language queries. Powered by LangChain and the Ollama local language model, the app creates an intelligent agent that understands the spreadsheet content and provides meaningful answers to user questions.

## Features
- Upload CSV, XLS, or XLSX files via a simple sidebar interface.
- Automatic conversion of Excel files to CSV format for processing.
- Interactive chat interface to ask questions about the uploaded spreadsheet.
- Session management with the ability to clear session and uploaded files.
- Uses LangChain's CSV agent with Ollama LLM for natural language understanding.
- Responsive and user-friendly UI with custom styling.

## Installation

### Prerequisites
- Python 3.8 or higher
- [Ollama](https://ollama.com/) installed and running locally with the `qwen2.5:latest` model available.

### Setup

1. Clone the repository or download the project files.

2. (Optional but recommended) Create and activate a virtual environment:

```bash
python -m venv myvenv
# On Windows
myvenv\Scripts\activate
# On Unix or MacOS
source myvenv/bin/activate
```

3. Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:

```bash
streamlit run app.py
```

2. In the sidebar, upload a CSV or Excel file (.csv, .xls, .xlsx).

3. Once uploaded, the app will process the file and build a LangChain agent.

4. Use the chat interface to ask questions about your spreadsheet data.

5. To clear the session and uploaded file, click the "Clear Session" button in the sidebar.

## Technical Details

### app.py
- Implements the Streamlit UI and session management.
- Handles file upload, saving the file locally, and clearing sessions.
- Displays chat messages with custom styling for user and bot.
- Uses `get_csv_agent_executor` from `main.py` to create the LangChain agent.
- Manages chat input and output, invoking the agent to answer queries.

### main.py
- `convert_to_csv(file_path, output_dir=None)`: Converts Excel files to CSV format; returns CSV path.
- `get_csv_agent_executor(file_path)`: Converts input file to CSV if needed, initializes Ollama LLM, and creates a LangChain CSV agent for querying the spreadsheet.

## Architecture
The app uses Streamlit for the frontend interface and session state management. The core logic leverages LangChain's CSV agent powered by a local Ollama language model (`qwen2.5:latest`) to interpret and answer natural language questions about spreadsheet data. Excel files are converted to CSV for compatibility. The agent is created dynamically upon file upload and invoked for each user query.
