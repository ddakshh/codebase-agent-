import json
from llm import ask_llm
from tools.list_files import list_files
from tools.read_files import read_file
from tools.qa import answer_ques
from tools.search_codes import search_code
from tools.summarize import summarize
from logger import log_agent_run


def agent_router (user_input):
    prompt= f"""
    you are brain of a ai code base explorer
    the user asked : "{user_input}"
    available tools :
    1. list_files 
        Use when user wants to see repository structure
       or know what files exist.
    2. summarize_file :
        Use when user wants summary/explanation
       of a specific file.  
    3. answer_ques :
        Use for general repository questions.
    respond only in valid json     
    Example:
    {{
        "tool": "list_files",
        "argument": "sample_repo"
    }}
    """
    decision_text = ask_llm(prompt)
    try:
        decision = json.loads(decision_text)
        return decision
    except json.JSONDecodeError:
        return{
            "tool": "error",
            "argument": "Invalid JSON from LLM"
        }    
user_input = input("Ask anything about the repo: ")
decision = agent_router(user_input)
tool = decision["tool"]
argument = decision["argument"]
if tool == "list_files":
    result = list_files("sample_repo")
elif tool == "summarize_file":
    result = summarize("sample_repo/app.py")
elif tool == "answer_ques":
    result = answer_ques(user_input, "sample_repo")
else:
    result = "Could not determine correct tool."
print("\nSELECTED TOOL:\n")
print(tool)
print("\nAGENT RESPONSE:\n")
print(result)
log_agent_run(
    user_input,
    tool,
    argument,
    result
)