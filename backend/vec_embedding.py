 

# from vec_tools import *
from vec_bert import *
# from vec_gpt import *
from vec_search import *
from vec_translate import *
from vec_gpt3 import *
from useVecImg import *



# --------------------
path = "/home/lighthouse/code_here/avatar_shu/backend/memory.json"
path_vector = "/home/lighthouse/code_here/avatar_shu/backend/memory_vector.json"

ifUse = False

# --------------------

with open(path, 'r') as f:
    data = json.load(f)
with open(path_vector, 'r') as f:
    data_vecter = json.load(f)

# --------------------
# 初始化
for index in data:
    item = data[index]
    try:
        item_vecter = data_vecter[index]
    except:
        item_vecter = {
            
            "id":index,
            "time": 0,
            "place": 0,
            "people": 0,
            "event": 0,
            "mood": 0,
            "details": 0,
            "impact": 0,
            "content": 0,
            "image":[]
            
        }
        data_vecter[str(index)] = item_vecter
with open(path_vector, 'w') as f:
    json.dump(data_vecter, f)

# ----------------------------
# vec
with open(path_vector, 'r') as f:
    data_vecter = json.load(f)

for index in data:
    item = data[index]
    print("---------index---------")
    print(index)
    # try:
    item_vecter = data_vecter[index]

    # ----------------------------
    try:
            
        if(item_vecter["time"] == 0 and item["time"]!= 0):
            data_vecter[index]["time"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["time"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - time")
    # ----------------------------
    try:
        if(item_vecter["place"] == 0 and item["place"]!= 0):
            data_vecter[index]["place"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["place"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - place")
    # ----------------------------
    try:
        if(item_vecter["people"] == 0 and item["people"]!= 0):
            data_vecter[index]["people"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["people"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - people")
    # ----------------------------
    try:
        if(item_vecter["event"] == 0 and item["event"]!= 0):
            data_vecter[index]["event"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["event"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - event")
    # ----------------------------
    try:
        if(item_vecter["mood"] == 0 and item["mood"]!= 0):
            data_vecter[index]["mood"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["mood"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - mood")
    # ----------------------------
    try:
        if(item_vecter["details"] == 0 and item["details"]!= 0):
            data_vecter[index]["details"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["details"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - details")
    # ----------------------------
    try:
        if(item_vecter["impact"] == 0 and item["impact"]!= 0):
            # print("--impact and follow-u---")
            # print(item["impact"])
            data_vecter[index]["impact"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["impact"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - impact")
    # ----------------------------
    try:
        if(item_vecter["content"] == 0 and item["content"]!= 0):
            data_vecter[index]["content"] = get_embeddings_byGPT3(translate_ja_to_en(ifUse,item["content"])) 
            # save
            print("saving....")
            with open(path_vector, 'w') as f:
                json.dump(data_vecter, f)
            print("saved...")
    except:print("error! - content")

    # ----------------------------
    # try:
    try:
        temp = item_vecter["image"] # list
    except:
        data_vecter[index]["image"] = []
    try:
        temp2 = item["image"] # list
    except:
        item["image"] = []



    if(len(item_vecter["image"]) != len(item["image"])!= 0):


        for img in item["image"]:
            url = img["url"]
            id = img["id"]

            image_path = "/home/lighthouse/code_here/avatar_shu/backend/memory/img/" + str(id) + ".png"
            vector = extract_vgg_features(image_path)
            data_vecter[index]["image"].append({
                "id":id,
                "vector":vector
            })
            # print(vector)
        # save
        print("saving....")
        with open(path_vector, 'w') as f:
            json.dump(data_vecter, f)
        print("saved...")
    # except:print("error! - image")
