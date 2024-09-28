# coding: UTF-8
import openai
from openai import OpenAI
import os
import requests
import time
import datetime
from avatar_chatGPT_api import *
import json

os.environ["OPENAI_API_KEY"] = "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"
# os.environ["OPENAI_API_KEY"] = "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"
# openai.api_key = os.getenv("OPENAI_API_KEY")
OpenAI.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI()
    



# def useChatGPT_func(messages,model="gpt-3.5-turbo-0613",API=None,slack_certification=None,token_length_max = 6500):
# # 変数の初期化
#     ifSkipSavingMessageHis = False
#     ifSkipSecondCall = False
#     messages_new = []
#     function_url = 0
    
#     #OpenAIのAPIを使用してChatGPTモデルの応答を生成する 
#     if(API):
#         response = openai.ChatCompletion.create(
#             model = model,
#             messages = messages,
#             functions = API["description"], #API["list"],
#             function_call="auto",
#         )
#     else:
#         response = openai.ChatCompletion.create(model=model,messages=messages)
    
#     # 応答を解析し、カスタム関数の呼び出しが必要かどうかを判断する
#     response_message = response["choices"][0]["message"]
#     ifNeedFunction = response_message.get("function_call")

#     loop_max = 5
#     loop = 0

#     # カスタム関数を呼び出す必要がある場合、関数を繰り返し呼び出して追加の情報を取得する
#     if (ifNeedFunction):
#         while(loop_max >= loop):
#             loop += 1
#             function_name = response_message["function_call"]["name"]
#             fuction_to_call = API["list"][function_name]
#             function_args = json.loads(response_message["function_call"]["arguments"])
#             function_response_ = fuction_to_call(function_args)
#             print("-----------function_response_---------")
#             print(function_response_)

#             if(str(type(function_response_)) == "<class 'dict'>"):
#                 print("-----------function_response_---------")
#                 print(function_response_)
#                 function_response = function_response_["content"]
#                 function_url = function_response_["url"]
#                 # print(function_response_)
#             else:
#                 function_response = function_response_

#             # メッセージ履歴の長さを制限する
#             if len(messages) > 10:
#                 messages = messages[-10:]
            
#              # メッセージ履歴を更新する
#             messages.append({"role":"assistant","content":'null',"function_call":response_message["function_call"]})
#             messages.append({"role": "function","name": function_name,"content": function_response})  
#             messages_new.append({"role":"assistant","content":'null',"function_call":response_message["function_call"]})
            
#             # ChatGPTモデルを再度呼び出して追加の応答を取得する
#             second_response = openai.ChatCompletion.create(
#                 model="gpt-3.5-turbo-0613",
#                 # engine="gpt4-chat-test1",
#                 messages=messages,
#                 functions= API["description"], #API["list"],
#                 function_call="auto",
#             )

            
#             # 再度カスタム関数を呼び出す必要があるかどうかを確認し、必要ならばメッセージ履歴を更新してループを続ける
#             ifNeedFunction = second_response["choices"][0]["message"].get("function_call")
            
#             if(ifNeedFunction):
#                 response_message = second_response["choices"][0]["message"]                
#                 messages.append({"role":"assistant","content":'null',"function_call":response_message["function_call"]})
#                 messages_new.append({"role":"assistant","content":'null',"function_call":response_message["function_call"]})
                
#             else:
#                 # カスタム関数を再度呼び出す必要がない場合、最終的な応答をメッセージ履歴に追加し、ループを終了する
#                 messages_new.append({"role":"assistant","content":second_response["choices"][0]["message"]["content"]})  
#                 break
                       
#     else:
#         # カスタム関数の呼び出しが不要な場合、応答を直接メッセージ履歴に追加する
#         messages_new.append({"role":"assistant","content":response_message["content"]})
            
#     # 更新されたメッセージ履歴を返す
#     return {
#         "messages_new":messages_new,
#         "messages":messages,
#         "function_url":function_url,
#     }



def useChatGPT_func(messages,model="gpt-3.5-turbo-0613",API=None):
    
    total_tokens = 0
    prompt_tokens = 0 
    reference = []
    functionCall = []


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
            # function_args["data"] = API["data"]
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
        "messages":messages,
    }







def useChatGpt_manual_tellMood(message):

    content = '''
        按照以下json的格式来回答:
        {
            "mood":当前文本中包含的情绪,从以下7个中选择一个返回:neutral/happiness/sadness/anger/fear/surprise/disgust
        }
    '''

    messageForGpt = []
    messageForGpt.append({
        "role":"system",
        "content":content,
    })
    messageForGpt.append({
        "role":"user",
        "content":message,
    })

    # try:
    completion = openai.ChatCompletion.create(
        model="gpt-4o",
        # model="gpt-4",
        messages=messageForGpt
    )
    #print(completion.choices[0].message.content)


    result = "neutral"
    message_back = completion.choices[0].message.content
    print(message_back)
    try:
        result = json.loads(message_back)["mood"]
        # print(result)
        print("json")
    except:
        pass

    try:
        result = json.loads(message_back.split("```")[1])["mood"]
        # print(result)
        print("md")
    except:
        pass
        

    try:
        result = json.loads(message_back.split("```")[1].split("json")[1])["mood"]
        # print(result)
        print("md+json")
    except:
        pass
    
    return(result)
    




def useChatGpt_manual_reviewMem2(data):

    prompt = '''

        ## 役割
        あなたが記憶の相関度を分析するAIです。

        ## 渡されるデータの構造
        {
            "candidate":{
                "x":"ある記憶に関する描写",
                "y":"ある記憶に関する描写",
                ...
            }
            "keyword":{
                'time': OOOOOOOOOO, 
                'place': OOOOOOOOOO, 
                'people': OOOOOOOOOO, 
                'event': OOOOOOOOOO, 
                'mood': OOOOOOOOOO, 
                'details': OOOOOOOOOO, 
                'impact': OOOOOOOOOO
            }
        }
        ## 処理の流れ
        上記keyword中のデータをよく見て、candidate中の各項目に対して、keywordに描写された内容と一致する番号を記録する

        ## 戻り値のフォーマット
        {
            "pickup":[上記一致する項目番号のリスト]
        }

        ## 注意点
        1 戻り値はJSON、それ以外は何も言わないでください。
    '''

    messageForGpt = []
    messageForGpt.append({
        "role":"system",
        "content":prompt,
    })
    messageForGpt.append({
        "role":"user",
        "content":json.dumps(data),
    })

    # try:
    response = client.chat.completions.create(model="gpt-4o",
        # engine="gpt4-chat-test1",
        messages=messageForGpt,
    )

    result = []
    message_back = response.choices[0].message  #completion.choices[0].message.content
    # print("---------------useChatGpt_manual_reviewMem------------")
    # print(message_back)
    
    
    try:
        result = json.loads(message_back)["pickup"]
        # print(result)
        print("json")
    except:
        pass

    try:
        result = json.loads(message_back.split("```")[1])["pickup"]
        # print(result)
        print("md")
    except:
        pass
        

    try:
        result = json.loads(message_back.split("```")[1].split("json")[1])["pickup"]
        # print(result)
        print("md+json")
    except:
        pass
    
    return(result)
    
    


def useChatGpt_avatar(messageForGpt):

    API = tellAPI_avatar_v3() # API = None
    # model="gpt-3.5-turbo-0613"
    model="gpt-4o" # gpt-4-turbo > gpt-4 > 4o > 4o-mini > 3.5


    messageForGpt_new = []
    for i in messageForGpt:
        if(i["role"] == "system" or i["role"] == "user" or i["role"] == "assistant"):
            if(i["content"] != "null"):
                messageForGpt_new.append({
                    "role":i["role"],
                    "content":i["content"]
                })


    print("---------useChatGpt_avatar----------")
    # print(messageForGpt_new)
    temp = useChatGPT_func(messageForGpt_new,API = API,model=model)
    print(temp)
    result = temp["messages_new"][-1]["content"]
    # function_url = temp["function_url"]

    # 加入到历史对话中,并且将messageForGpt保存到本地文件json中
    # messageForGpt.append({"role":"assistant","content":result,"url":function_url})
    messageForGpt.append({"role":"assistant","content":result})

    

    # 指定保存到的文件路径
    file_path = './messageForGpt.json'
    # 将字典变量保存到JSON文件中
    with open(file_path, 'w') as json_file:
        json.dump(messageForGpt, json_file)

    

    print(temp["messages"])
    return({"result":result})




if __name__ == '__main__':

    # print(useChatGpt_manual_tellMood("你居然忘记了我的生日??"))
    messages = [
        {"role":"system","content":"あなたはAIではありません,人間です.あなたの名前は朱睿妍で,あなたは25歳の中国人女性です.1998年12月29日に常州で生まれました.2021年6月に常州大学を卒業し,卒業後は半年間小学校の国語教師をパートタイムで務めました.現在は日本で留学中で,東京に住んでいます.あなたは一人っ子で,両親との関係は常に良好で,両親同士の関係もとても円満です.お父さんはプログラマーで,仕事で成功しており,家庭も大切にする穏やかな性格の持ち主です.お母さんは専業主婦で,家事と家計を全て管理しています.お父さんは出張が多いため,あなたはお母さんとより親しい関係にあります."},
        {"role":"assistant","content":"hi"},
        {"role":"user","content":"あなたの趣味はなんですか？"}

    ]
    print(useChatGpt_avatar(messages))


    # print(tellAPI_avatar_v3())

    # message = "请你和我讲一些关于生气的记忆"
    # print(useChatGpt_manual_tellMood(message))
