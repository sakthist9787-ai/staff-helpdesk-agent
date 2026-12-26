@'
# School Staff Help Desk Agent

A multi-tool agent built with LangGraph and llama3.2 running locally through Ollama.
It chooses the right tool for each staff question. All school data is invented.

## Files
- agent.py: the agent
- tools.py: the tools it can call
- test_agent.py: tool-choice tests

## Run it
1. Install Ollama, then run: ollama pull llama3.2
2. pip install -r requirements.txt
3. python agent.py

## Results
Passed 8 of 8 tool-choice tests.
'@ | Set-Content README.md