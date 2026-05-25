from tools.read_files import read_file
from llm import ask_llm
def summarize(path):
    content =  read_file(path)
    if "error" in content:
        return content 
    prompt = f"""
    you are a senior software developer 
    analyze this code inside this given file and explain :
    1. What does the file do
    2. functions inside the code and its use 
    3. main libraries used 
    4. overall purpose
    keep the explanation beginner friendly 
    code : {content} 
    """
    summary = ask_llm(prompt)
    return summary

    


    

