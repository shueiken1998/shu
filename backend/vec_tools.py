import numpy as np
from scipy.spatial.distance import cosine
from operator import itemgetter
# from vec_chatgpt import *
import time
from vec_bert import *
from vec_gpt import *
from vec_search import *
import json




def make_list(string_list):

    data_list = []
    index = 1
    for i in string_list:
        data_list.append({
            "index":index,
            "content":i,
            "vector":gpt_text_to_vector(i)
            #bert_text_to_vector_2(i)  # gpt_text_to_vector(i)
        })
        index += 1
    return data_list




if __name__ == "__main__":

    


    # string_list = [
    #     "a man was killed",
    #     "a man was killed twice",
    #     "morning, I went made myself breakfast",
    #     "he killed a man",
    #     "summer,sea,seafood,relax",
    #     "during the second World War, he was sent to Vitnam for a battle that ...",
    #     "the War was a disaster , millions of people dead",
    # ]
    # string_list = [
    #    "浮間公園",
    #    "豊島区立南長崎スポーツセンター",
    #    "自宅",
    #    "救急車",
    #    "下落合駅",
    #    "新宿駅",
    #    "新宿",
    #    "駅",
    # ]
    # string_list = [
    #    "男性",
    #    "女性",
    #    "王様",
    #    "女王",
    # ]
    # data_list = make_list(string_list)
    # compare_similarity(data_list)



        # except:
        #     print("error!")



    # string_list = []
    # for i in data:
    #    string_list.append(i["place"]) 

    # data_list = make_list(string_list)
    # compare_similarity(data_list)

    t = "Shimo Ochiai"
    a = "Shimo-Ochiai Station"
    b = "kamakura" 

    vt = bert_text_to_vector_2(t)
    va = bert_text_to_vector_2(a)
    vb = bert_text_to_vector_2(b)

    data_list = [
        {"vector":vt, "content":t,"index":1},
        {"vector":va, "content":a,"index":2},
        {"vector":vb, "content":b,"index":3}
    ]
    print(compare_similarity(data_list))

