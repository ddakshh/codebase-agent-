import os
def read_file(path):
    if not os.path.exists(path):
        return "File does not exist"
    try:
        with open(path,"r", encoding="utf-8")as file:
            content = file.read()
        return content
    except Exception as e :
        return f"error reading the file : {e}"
    

    

    

