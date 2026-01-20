# Thoughtful AI Support Agent

A simple customer support AI Agent built with Python and Streamlit to assist users with questions about Thoughtful AI's automation agents (EVA, CAM, PHIL).

## Features

- **Predefined Knowledge Base**: Instantly answers common questions about EVA, CAM, and PHIL using a local dataset.
- **Fuzzy Matching**: Robustly understands user queries even with typos or different phrasing.
- **LLM Fallback**: Can optionally connect to OpenAI (if an API key is provided) to answer general questions not covered by the predefined data.
- **User-Friendly UI**: Clean chat interface built with Streamlit.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yakuponur/tgt_test.git
    cd tgt_test
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  Run the application:
    ```bash
    streamlit run app.py
    ```

## Usage

- Type your question in the chat input.
- Example questions:
    - "What does EVA do?"
    - "Tell me about PHIL."
- To enable general AI responses, enter your OpenAI API key in the sidebar.

## logic

The agent uses a combination of `thefuzz` for fuzzy string matching and a custom token set intersection check to ensure high accuracy and minimize false positives.
