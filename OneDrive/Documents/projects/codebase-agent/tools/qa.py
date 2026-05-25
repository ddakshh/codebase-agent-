from tools.read_files import read_file
from tools.search_codes import search_code
from llm import ask_llm
def answer_ques (questuins,repo_path):
    keywords = questuins.split()
    all_result=[]
    for keyword in keywords:
        results = search_code(keyword,repo_path)
        all_result.extend(results)
    unique_files= set()
    context=""
    for result in all_result:
        file_path = result["file"]
        if file_path not in unique_files:
            unique_files.add(file_path)
            content = read_file(file_path)
            context+= f"\n file: {file_path}\n"
            context+= content
            context+= "\n"
    prompt = f"""
    you are a spftware engineer 
    answer the repository question:
    {questuins}
    repository context :
    {context}
give biggener freindly answers
    """
    return ask_llm(prompt)


