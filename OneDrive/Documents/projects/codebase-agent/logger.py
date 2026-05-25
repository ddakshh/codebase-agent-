from datetime import datetime
def log_agent_run(user_input, tool, argument, output):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"""
TIME: {timestamp}
USER INPUT: {user_input}
SELECTED TOOL: {tool}
ARGUMENT: {argument}
OUTPUT:
{output}
------------------------------------------------------------
"""
    with open("logs/agent_logs.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)