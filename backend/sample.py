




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
