

import numpy as np
from scipy.spatial.distance import cosine
# from scipy.sparse import csr_matrix
import numpy as np
from operator import itemgetter
# from vec_chatgpt import *
import time
from vec_bert import *
from vec_translate import *
# from vec_gpt import *
import json
from vec_gpt3 import *



def compare_similarity(data_list):
    # {vector,content,index}

    results = []
    size = len(data_list)
    # Compute similarity for each pair of vectors
    for i in range(size):
        for j in range(i + 1, size):
            sim = 1 - cosine(data_list[i]['vector'], data_list[j]['vector'])

            string = [data_list[i]['content'],data_list[j]['content']]
            results.append((data_list[i]['index'], data_list[j]['index'], sim,string))
    # sort results 
    results = sorted(results, key=itemgetter(2), reverse=True)

    return(results)



def compare_similarity_printOut(data_list):

    results = []
    size = len(data_list)
    # Compute similarity for each pair of vectors
    for i in range(size):
        for j in range(i + 1, size):
            sim = 1 - cosine(data_list[i]['vector'], data_list[j]['vector'])

            string = [data_list[i]['content'],data_list[j]['content']]
            results.append((data_list[i]['index'], data_list[j]['index'], sim,string))
    # sort results 
    results = sorted(results, key=itemgetter(2), reverse=True)

    # Output results
    print(0)
    print("------------------------------------------")
    for item in results:
        print(f"{item[0]}和{item[1]}的相似度为:{item[2]}")
        print("  - " + item[3][0])
        print("  - " + item[3][1])
        print(0)


def compare_similarity_fromMemory(target,tag):

    # ------------------------------
    ifTranslate = False

    # ------------------------------

    try:
        if(type(isinstance(target, str)) and target != ""):
            # database
            path_vector = "/home/lighthouse/code_here/avatar_shu/backend/memory_vector.json"
            with open(path_vector, 'r') as f:
                data_list = json.load(f)

            print("starting...")
            # target init ....
            # ----------------------
            target = translate_ja_to_en(ifTranslate,target)
            # print("-------target--------")
            # print(target)
            vector_target =  get_embeddings_byGPT3(target)

            results = []
            # Compute similarity for each pair of vectors
            for key in data_list.keys():
                # print(key)
                # print(data_list[key][tag])
                # print(data_list[key])

                if(data_list[key][tag] != 0):
                    sim = 1 - cosine(data_list[key][tag], vector_target)
                    results.append((key,sim))

            # sort results 
            # print(results)
            results = sorted(results, key=itemgetter(1), reverse=True)
            # print(results[:3])
            return(results[:3])
        else:
            # print([])
            return([])
    except:
        return([])

    

def compare_similarity_withTarget(target,data_list):

    results = []
    size = len(data_list)
    # Compute similarity for each pair of vectors
    for i in range(size):
        sim = 1 - cosine(target, data_list[i]['vector'])
        results.append({"index":data_list[i]['index'],"sim" : sim})
    # sort results 
    # results = sorted(results, key=itemgetter(2), reverse=True)

    sorted_list = sorted(results, key=lambda x: x['sim'], reverse=True)

    return(sorted_list)




if __name__ == "__main__":

    

    # path = "/home/lighthouse/code_here/avatar_shu/backend/memory.json"
    # path_vector = "/home/lighthouse/code_here/avatar_shu/backend/memory_vector.json"
    # with open(path, 'r') as f:
    #     data = json.load(f)
    # with open(path_vector, 'r') as f:
    #     data_vecter = json.load(f)


    # list_people = []
    # for index in data_vecter:
    #     if(data_vecter[index]["people"] != 0):
    #         vectorHere = np.array(data_vecter[index]["people"])
    #         # print(np.array(data_vecter[index]["people"])) 
    #         print(vectorHere.ndim)
    #         list_people.append({
    #             "vector":vectorHere ,
    #             "index":index,
    #             # "content":str(index)
    #         })
    #     else:
    #         print("0 detected")


    # text = "俺"
    # target = bert_text_to_vector_jp(text)
    # print(compare_similarity_withTarget(target,list_people))


    # people之外的其他的索引结果,
    # sim + ...... Score(memoryItem)
    # 输入memoryItem,得到输入相似memoryItem的排序


    target = "熱が出る"
    tag = "content"
    print(compare_similarity_fromMemory(target,tag))



    pass

    
