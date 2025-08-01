import os
import pandas as pd
from langchain_ollama import ChatOllama
from langchain_experimental.agents import create_csv_agent


def convert_to_csv(file_path: str, output_dir: str = None) -> str:
    """
    Converts an Excel file (.xls or .xlsx) to CSV. 
    If input is already CSV, it returns the original path.

    Args:
        file_path (str): Path to the input .csv/.xls/.xlsx file.
        output_dir (str, optional): Directory to save the CSV. Defaults to input file's directory.

    Returns:
        str: Path to the resulting CSV file.
    """
    file_ext = os.path.splitext(file_path)[1].lower()

    if file_ext == '.csv':
        print(f"[Info] Input is already a CSV file: {file_path}")
        return file_path

    elif file_ext in ['.xls', '.xlsx']:
        df = pd.read_excel(file_path)

        if output_dir is None:
            output_dir = os.path.dirname(file_path)

        base_name = os.path.splitext(os.path.basename(file_path))[0]
        csv_file_path = os.path.join(output_dir, f"{base_name}.csv")

        df.to_csv(csv_file_path, index=False)
        print(f"[Info] Converted Excel to CSV: {csv_file_path}")
        return csv_file_path

    else:
        raise ValueError(f"Unsupported file extension: {file_ext}. Supported: .csv, .xls, .xlsx")


def get_csv_agent_executor(file_path: str):
    """
    Given a path to a .csv/.xls/.xlsx file, returns an agent that can answer natural language queries.

    Args:
        file_path (str): Path to the file.

    Returns:
        agent_executor: A LangChain agent ready to be used with `invoke("your question")`.
    """
    # Convert file to CSV if needed
    csv_path = convert_to_csv(file_path)

    # Initialize local LLM via Ollama
    llm = ChatOllama(
        model="qwen2.5:latest"
    )

    # Create the CSV Agent
    agent_executor = create_csv_agent(
        llm=llm,
        path=csv_path,
        agent_type="openai-tools",
        verbose=True,
        allow_dangerous_code=True
    )

    return agent_executor



