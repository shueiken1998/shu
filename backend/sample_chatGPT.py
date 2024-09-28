# coding: UTF-8
import openai
from openai import OpenAI
import os
import requests
# from gptgate_miniSQL import *
import time
from SQL_messageHis import *
from SQL_gptData import *
from chatGPT_API import *
from chatGPT_Template import *
import datetime
from openai import AzureOpenAI
import json


# minisql = MiniSQL("chatgpt_memory")

# ----------------------------------------------------------------------
# nin - openai -api
os.environ["OPENAI_API_KEY"] = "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"
OpenAI.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI()
ifAzure = False
# ----------------------------------------------------------------------


def useChatGpt(gptData,messageForGpt,API=None,reference=0):
    # from useChatGpt_gues


    model = gptData["model"]
    preset_system = gptData["preset_system"]
    if(reference):
        preset_system = preset_system + template_useThisReference["prompt"] + reference

    if(model == "default"):
        model = "gpt-3.5-turbo"

    if(model == "gpt-4"):
        # model = "gpt-4-0125-preview"
        model = "gpt-4o"
    
    messageForGpt_new = []

    for i in messageForGpt:
        messageForGpt_new.append({
            "role":i["role"],
            "content":i["content"]
        })
    messageForGpt = messageForGpt_new
    # 删除最前的对话（如果超过特定数量的话）
    length = len(messageForGpt)
    if(length > 5):
        deltaNum = length - 10
        messageForGpt = messageForGpt[deltaNum:]

    if(preset_system != "0" and preset_system != "" and preset_system != 0):
        messageForGpt.insert(0, {
            "role": "system",
            "content":preset_system
        })  # 在索引 0 处插入元素 1

        
    print("-------------preset_system---------")
    print(preset_system) # None 0607
    
    data = useChatGPT_func(messageForGpt,model=model,API=API)
    message_back = data["messages_new"][-1]["content"]
  
    # usage_add(userid,gptid,data["prompt_tokens"],data["total_tokens"],model) 
    return({
        "message_back":message_back,
        "prompt_tokens":data["prompt_tokens"],
        "total_tokens":data["total_tokens"],
        "model":data["model"],
        "reference":data["reference"],
        "functionCall":data["functionCall"]
    })
    
    



def useChatGPT_func(messages,model="gpt-3.5-turbo-0613",API=None):
    
    total_tokens = 0
    prompt_tokens = 0 
    reference = []
    functionCall = []

    if(ifAzure):
        model="gpt4o-test-1"

    messages_new = []
    if(API):
        response = client.chat.completions.create(model=model,
            # engine="gpt4-chat-test1",
            messages=messages,
            functions= API["description"], #API["list"],
            function_call="auto"
        )


    else:
        response = client.chat.completions.create(model=model,messages=messages)
    # print("response---------------------------")
    # print(response)
    response_message = response.choices[0].message
    print(response.usage.total_tokens)
    try:
        prompt_tokens = prompt_tokens + int(response.usage.prompt_tokens)
        total_tokens = total_tokens + int(response.usage.total_tokens)
    except:
        pass
    try:
        ifNeedFunction = response_message.function_call
    except:
        ifNeedFunction = False
    

    loop_max = 10  # maxium loops allowed:
    loop = 0
    # 定義したfunctionを呼ぶかどうかの処理-------------------------------
    if (ifNeedFunction):
        while(loop_max >= loop):
            function_name = response_message.function_call.name
            fuction_to_call = API["list"][function_name]
            function_args = json.loads(response_message.function_call.arguments)
            # function_args["data"] = {"notebook":API["data"]["notebook"]}
            function_args["data"] = API["data"]
            # print("function_args-----------")
            # print(function_args)
            function_response = fuction_to_call(function_args)
            functionCall.append({"function_name":function_name,"function_args":function_args})

            # print("function_response-----------")
            # print(function_response)
            reference.append(function_response)   

            function_call_info = {
                "arguments":response_message.function_call.arguments,
                "name":response_message.function_call.name
            }  
            # 第二次调用gpt来分析函数返回的数据
            messages.append({"role":"assistant","content":'null',"function_call":function_call_info}) #response_message.function_call
            messages.append({"role": "function","name": function_name,"content": function_response})  
            messages_new.append({"role":"assistant","content":'null',"function_call":function_call_info}) #response_message.function_call
            
            second_response = client.chat.completions.create(
                model=model,
                messages=messages,
                functions= API["description"], #API["list"],
                function_call="auto"
            )
            ifNeedFunction = second_response.choices[0].message.function_call

            try:
                prompt_tokens = prompt_tokens + int(second_response.usage.prompt_tokens)
                total_tokens = total_tokens + int(second_response.usage.total_tokens)
            except:
                pass
            
            # 如果还是需要调用函数
            if(ifNeedFunction):
                response_message = second_response.choices[0].message   
                function_call_info = {
                    "arguments":response_message.function_call.arguments,
                    "name":response_message.function_call.name
                }             
                messages.append({"role":"assistant","content":'null',"function_call":function_call_info})
                messages_new.append({"role":"assistant","content":'null',"function_call":function_call_info})

            # 如果已经不需要函数的话就直接输出 
            else:
                messages_new.append({"role":"assistant","content":second_response.choices[0].message.content})  
                break
                    
    else:
        messages_new.append({"role":"assistant","content":response_message.content})

    return {
        "messages_new":messages_new,
        "total_tokens":total_tokens,
        "prompt_tokens":prompt_tokens,
        "model":model,
        "reference":reference,
        "functionCall":functionCall,
    }




    

def useChatGpt_ifNeedRAG(userAsk,API):

    notebookList = API["data"]["list"]
    ask = {
        "userAsk":userAsk,
        "notebookList":notebookList,
    }
    messageForGPT = [
        {"role":"system","content":template_ifNeedRAG["prompt"]},
        {"role":"user","content":json.dumps(ask, indent=4)}
    ]
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messageForGPT,
    )
    # print(response)
    result = response.choices[0].message.content
    r2 = extracJson(result)
    
    try:
        r3 = r2["ifNeedRag"]
        print(int(r3))
        return(r3)
    except:
        return(1) # 如果出错默认启用RAG







if __name__ == '__main__':

    # notebook = [
    #     {"title":"商品的产地","content":"商品A:扬州 , 商品B:北京 , 商品C:东京, 除此之外的商品的产地目前不清楚."},
    #     {"title":"作业的URL","content":"https:pan.baidu.com/s/sdsi82dsa8"},
    #     {"title":"代办事项","content":"买菜"},
    #     ]

    # messageForGpt = [
    #     {"role":"user","content":"作业的链接是"}
    # ]

    # gptid = 50001
    # gptData = gptData_tell(gptid)

    # model="gpt-3.5-turbo-0613"
    # API = tellAPI(notebook) # API = None
    # print(useChatGPT_func(messages,API = API,model="gpt-3.5-turbo-0613")["messages_new"][-1]["content"])
    # print(useChatGpt(gptData,messageForGpt,API=API))

    userAsk = "「该商品的美白效果非常好」这句话违反宣传法嘛?"
    API = {"data":{"list":"商品A的销量 / 商品B的销量"}}
    result = useChatGpt_ifNeedRAG(userAsk,API)
    print(result)

    pass
