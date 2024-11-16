
import json
from avatar_miniSQL import *


minisql = MiniSQL("chatgpt_memory")

json_path = "/home/lighthouse/code_here/avatar_shu/backend/memory.json"
with open(json_path, 'r') as f:
    data_list = json.load(f)

# print(data_list)
for index in range(1,len(data_list)+1):
    mem = data_list[str(index)]
    
    print("----print(mem)---")
    print(mem)
    try:
        for img in mem["image"]:
            
            id = img["id"]
            file_path = "/home/lighthouse/code_here/avatar_shu/backend/memory/img/" + str(id) + ".png"
            filename = "demo-shu/memory/img/img_"+str(id)+ "_" +str(int(time.time()))+".png"

            minisql.uploadFromFilename(filename,file_path) 
            url = minisql.public_make_blob_public(filename)   
            print(url)
            img["url"] = url
    except:
        pass


with open(json_path, 'w', encoding='utf-8') as json_file:
    json.dump(data_list, json_file, ensure_ascii=False, indent=4)