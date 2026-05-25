import os
def search_code(keyword,path):
    result=[]
    for root , dirs , files in os.walk (path):
        for file in files:
           full_paath = os.path.join(root,file)
           try :
               with open (full_paath,"r",encoding="utf-8")as f :
                   lines = f.readlines()
                   for line_number , line in enumerate(lines, start = 1):
                       if keyword.lower() in line.lower():
                           result.append ({
                               "file": full_paath ,
                               "line" : line_number ,
                               "content" : line.strip() 
                            })
           except Exception:

        
               pass
    return result


                          
