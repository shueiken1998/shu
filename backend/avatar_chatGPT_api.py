# coding: UTF-8
import os
import requests
# from avatar_miniSQL import *
import time
import datetime
import json
import openai

# minisql = MiniSQL("chatgpt_memory")
from avatar_chatGPT_memory import *
from avatar_chatGPT import *
from vec_bert import *
from vec_translate import *
from vec_search import *
from collections import Counter



# def compare_similarity_fromMemory(target,tag):
#     try:
#         if(type(isinstance(target, str)) and target != ""):
#             # database
#             path_vector = "/home/lighthouse/code_here/avatar_shu/backend/memory_vector.json"
#             with open(path_vector, 'r') as f:
#                 data_list = json.load(f)

#             # target init ....
#             target = translate_ja_to_en(target)
#             print("-------target--------")
#             print(target)
#             vector_target =  bert_text_to_vector_2(target)

#             results = []
#             # Compute similarity for each pair of vectors
#             for key in data_list.keys():
#                 # print(key)
#                 # print(data_list[key][tag])
#                 # print(data_list[key])

#                 if(data_list[key][tag] != 0):
#                     sim = 1 - cosine(data_list[key][tag], vector_target)
#                     results.append((key,sim))

#             # sort results 
#             print(results)
#             results = sorted(results, key=itemgetter(1), reverse=True)
#             print(results[:3])
#             return(results[:3])
#         else:
#             print([])
#             return([])
#     except:
#         return([])


def api_findMemByVector(args):

    def most_common_elements(lst):
        counts = Counter(lst)
        sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
        return [item[0] for item in sorted_counts[:5]]

    print(args)  

    try:
        time = args["time"]
    except:
        time = ""
    try:
        place = args["place"]
    except:
        place = ""
    try:
        people = args["people"]
    except:
        people = ""
    try:
        event = args["event"]
    except:
        event = ""
    try:
        mood = args["mood"]
    except:
        mood = ""
    try:
        details = args["details"]
    except:
        details = ""
    try:
        impact = args["impact"]
    except:
        impact = ""
    try:
        content = args["content"]
    except:
        content = ""
    

    list_time = compare_similarity_fromMemory(time,"time")
    list_place = compare_similarity_fromMemory(place,"place")
    list_people = compare_similarity_fromMemory(people,"people")
    list_event = compare_similarity_fromMemory(event,"event")
    list_mood = compare_similarity_fromMemory(mood,"mood")
    list_details = compare_similarity_fromMemory(details,"details")
    list_impact = compare_similarity_fromMemory(impact,"impact")
    list_content = compare_similarity_fromMemory(content,"content")

    # print(list_time)

    total = []
    for i in list_time:
        total.append(i[0])
    for i in list_place:
        total.append(i[0])
    for i in list_people:
        total.append(i[0])
    for i in list_event:
        total.append(i[0])
    for i in list_mood:
        total.append(i[0])
    for i in list_details:
        total.append(i[0])
    for i in list_impact:
        total.append(i[0])
    for i in list_content:
        total.append(i[0])

    print(total)

    results = most_common_elements(total)
    # 通过result中的id(str),拿到真正的记忆数据
    # memory.json
    # 返回一个字符串 json.dump(...)转化成json,,,


    # print(results[0])
    # vector_time = bert_text_to_vector_2(time)
    # vector_place = bert_text_to_vector_2(place)
    # vector_people = bert_text_to_vector_2(people)
    # vector_event = bert_text_to_vector_2(event)
    # vector_mood = bert_text_to_vector_2(mood)
    # vector_details = bert_text_to_vector_2(details)
    # vector_impact = bert_text_to_vector_2(impact)

    print("----------results-----------")
    # print(results[0])
    print(results)

    path_vector = "/home/lighthouse/code_here/avatar_shu/backend/memory.json"
    with open(path_vector, 'r') as f:
        data_list = json.load(f)

    # 取出3条
    # 另一个gpt分析是否相关
    candidate = {}
    indexNum = 1
    for index in range(0,len(results)):
        if(indexNum <= 5):
            candidate[str(int(results[index]))] = data_list[str(int(results[index]))]["content"]
        indexNum += 1
    
    print("---------candidate---------")
    print(candidate)
    print(args)

    data = {
        "candidate":candidate,
        "keyword":args
    }

    pickup = useChatGpt_manual_reviewMem2(data)
    print(pickup)


    resultForGPT = "以下の記憶がありました："
    for i in pickup:
        resultForGPT += "\n" + str(i) + ". " + data_list[str(i)]["content"]

        if (len(data_list[str(i)]["image"]) != 0):
            resultForGPT += "\nまた、この記憶に関する画像は以下となる:\n"
            for img in data_list[str(i)]["image"]:
                resultForGPT += img["name"] + ":" + img["url"] + "\n"



    # resultForGPT = "以下の記憶がありました：" 
    # indexNum = 1
    # for index in range(0,len(results)):
    #     if(indexNum <= 3):
    #         resultForGPT += "\n" + str(indexNum) + ". " + data_list[str(int(results[index]))]["content"]
    #     indexNum += 1

    # resultForGPT = "以下の記憶がありました：" + data_list[str(int(results[0]))]["content"]
    # print("----------resultForGPT-----------")
    # print(resultForGPT)
    return(resultForGPT)





def api_findMem(args):

    keyword = args["keyword"]
    try:
        return(str(keyword)+ " : " + str(lib_mem[str(keyword)]))
    except:
        return("このデータは存在しない")





def api_findImg(args):

    keyword = args["keyword"]

    try:
        return({
            # "content":str(keyword)+ " : " + str(lib_img[str(keyword)]),
            "content":"これです。",
            "url":str(lib_img[str(keyword)])
        })
    except:
        return({
            "content":"このデータは存在しない",
            "url":0
        })

    # try:
    #     return(str(keyword)+ " : " + str(lib_img[str(keyword)]))
    # except:
    #     return("このデータは存在しない")

#--------------------------------------------------------------------

def tellAPI_avatar_v2():

    str_keys = ""
    if(lib_mem != {}):
        for i in list(lib_mem.keys()):
            str_keys = str_keys + i + " / "

    str_keys2 = ""
    if(lib_img != {}):
        for i in list(lib_img.keys()):
            str_keys2 = str_keys2 + i + " / "
    

    API_test_avatar_v2 = {
        "list":{
            "api_findMem":api_findMem,
            "api_findImg":api_findImg,
        },
        "description":[
            {
                "name": "api_findMem",
                "description": "查找特定记忆的具体信息(当前有以下记忆的目录："+str_keys+")",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "keyword": {
                            "type": "string",
                            "description": "记忆的关键字(标题),在检索的时候必须参考当前现有记忆的目录"
                        },
                    },
                    "required": ["keyword"]
                }
            },
            {
                "name": "api_findImg",
                "description": "查找特定图片的具体信息(当前有以下图片："+str_keys2+")",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "keyword": {
                            "type": "string",
                            "description": "图片的标题,在检索的时候必须参考当前现有图片的目录"
                        },
                    },
                    "required": ["keyword"]
                }
            }
        ]
    }

    return(API_test_avatar_v2)




def tellAPI_avatar_v3():
    
    API_test_avatar_v3 = {
        "list":{
            "api_findMem":api_findMemByVector,
        },
        "description":[
            {
                "name": "api_findMem",
                "description": "查找特定记忆的具体信息,通过以下的各种关键字查找,查到的记忆也有可能包不相关的内容,无视不相关的内容",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "time": {
                            "type": "string",
                            "description": "时间(不知道的话就空着)"
                        },
                        "place": {
                            "type": "string",
                            "description": "地点(不知道的话就空着)"
                        },
                        "people": {
                            "type": "string",
                            "description": "人物(不知道的话就空着)"
                        },
                        "event": {
                            "type": "string",
                            "description": "事件(不知道的话就空着)"
                        },
                        "mood": {
                            "type": "string",
                            "description": "心情(不知道的话就空着)"
                        },
                        "details": {
                            "type": "string",
                            "description": "细节(不知道的话就空着)"
                        },
                        "impact": {
                            "type": "string",
                            "description": "事件相关的影响(不知道的话就空着)"
                        },
                        "content": {
                            "type": "string",
                            "description": "进行全文搜索(可以输入任意关键字,没有就空着)"
                        },


                    },
                    "required": ["time","place","people","event","mood","details","impact","content"]
                }
            },
        ]
    }

    return(API_test_avatar_v3)




def tellAPI_avatar_v1():
    # 将记忆库里面的所有记忆的标题整理出来(str_keys)
    str_keys = ""
    if(lib_mem != {}):
        for i in list(lib_mem.keys()):
            str_keys = str_keys + i + " / "

    API_test_avatar_v1 = {
        "list":{
            "api_findMem":api_findMem,
        },
        "description":[
            {
                "name": "api_findMem",
                "description": "查找特定记忆的具体信息(当前有以下记忆的目录："+str_keys+")",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "keyword": {
                            "type": "string",
                            "description": "记忆的关键字(标题),在检索的时候必须参考当前现有记忆的目录"
                        },
                    },
                    "required": ["keyword"]
                }
            },
        ]
    }

    return(API_test_avatar_v1)



# 
if __name__ == '__main__':


    # print(tellAPI_avatar_v2())
    # args = {}
    # args["keyword"]= "图片1"
    # print(api_findImg(args))

    args = {}
    args["time"] = "2024年4月7日"
    args["place"] = "下落合駅"
    args["people"] =  "私、友人のzat"
    args["event"] = "友人の見送り"
    args["mood"] =  "悲しい"
    args["details"] = "見送りの前に、2024年4月6日、一緒に桜を見に行き、うちの近くの居酒屋で飲み、うちで一晩泊まりました。"
    args["impact"] = 0
    

    print(api_findMemByVector(args))


    
    pass



