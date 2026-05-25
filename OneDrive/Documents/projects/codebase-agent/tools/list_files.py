import os 
def list_files(path):
    results = []
    if not os.path.exists (path):
        return  "path doesnt exist"
    for root , dirs , files  in os.walk(path):
        for file in files :
            full_path = os.path.join(root,file)
            results.append(full_path)
    return results
            
        


