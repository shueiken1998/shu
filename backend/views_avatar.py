# -*- coding: UTF-8 -*-

from flask import Flask, render_template, flash, request, jsonify,redirect,abort
#from slackeventsapi import SlackEventAdapter
import time
import requests
from flask_cors import CORS
from avatar_chatGPT import *
from avatar_chatGPT_api import *
from simplelog import logger
from datetime import datetime; 
import socket
from avatar_chatGPT_memory import *
import json
import hashlib
from avatar_voice import *





def avatar_requireVoice():

    def file_exists_as_int(file_path):
        # 使用 os.path.isfile() 检查文件是否存在
        return 1 if os.path.isfile(file_path) else 0

    def text_to_md5(text):
        # 创建一个md5哈希对象
        md5_hasher = hashlib.md5()
        
        # 更新哈希对象，注意需要编码成字节类型
        md5_hasher.update(text.encode('utf-8'))
        
        # 获取十六进制的MD5字符串
        md5_hex = md5_hasher.hexdigest()
        
        return md5_hex

    try:

        statusCode = 0
        # try:
            # フロントエンドから送信されたjsonを取得する
        json_data = request.json
        text = json_data["text"]
        
        id = text_to_md5(text)
        file_path = "/home/lighthouse/code_here/avatar_shu/backend/temp/" + str(id) + ".mp3"


        if(file_exists_as_int(file_path)):
            temp_ = {
                "url":"https://storage.googleapis.com/chatgpt_memory/demo-shu/memory/voice/" + str(id) + ".mp3",
            } 
        else:
            temp_ = {
                "url":useVoice(text),
            } 
    except:
        temp_ = {
            "url":0,
        } 

    # 返却するデータをjsonに変換する
    temp = jsonify(temp_)
    temp.headers.add("Access-Control-Allow-Origin", "*")  # 允许访问该资源的外域 URL。*允许来自任何域的请求

    # jsonをフロントエンドに返す
    return (temp)
    




def avatar_talk2AI():
    statusCode = 0
    # try:
        # フロントエンドから送信されたjsonを取得する
    json_data = request.json

        # jsonからchatHistory（フロントエンドから送られた変数）を取り出す
    chatHistory = json_data["chatHistory"]

    # chatHistoryから不要なデータ（time）をフィルタリングする
    messageForGpt = []
    for i in chatHistory:
        messageForGpt.append(i)

    # OpenAI APIを通じてGPTモデルを呼び出す
    data = useChatGpt_avatar(messageForGpt)
    result = data["result"]
    # url = data["url"]
    
    # GPTが生成した回答を履歴の対話に追加する
    chatHistory.append({
        "role":"assistant",
        "content":result,
        # "url":url,
    })

    # 将聊天记录保存到gcloud - cloud storage
    # filename_gptmemory = "test_avatar_messageHis"
    # minisql.uploadData(filename_gptmemory,chatHistory)

    # 让gpt判断上述回答到心境mood
    # try:
    #     mood = useChatGpt_manual_tellMood(result)
    # except:
    #     mood = "neutral"
    mood = "neutral"

    # 上述のデータを統合してフロントエンドに返す
    temp_ = {
        "returnData":chatHistory,
        "mood":mood,
        "statusCode":1,
    }   

    # 返却するデータをjsonに変換する
    temp = jsonify(temp_)
    # except:
    #     temp = jsonify(0)
    temp.headers.add("Access-Control-Allow-Origin", "*")  # 允许访问该资源的外域 URL。*允许来自任何域的请求

    # jsonをフロントエンドに返す
    return (temp)

    



def avatar_fetchHistory():


    # 指定要加载的JSON文件路径
    file_path = './messageForGpt.json'
    # 从JSON文件中加载数据
    with open(file_path, 'r') as json_file:
        messageForGpt = json.load(json_file)
    # 打印加载的数据
    print(messageForGpt)

    try:

        # 从上一步保存到json中读取出messageForGpt
        
        temp_ = {
            "name":name,
            "preset":preset,
            "returnData":[],
            "statusCode":1,
            "messageForGpt":messageForGpt
        }   
        temp = jsonify(temp_)
    except:
        temp = jsonify(0)
    temp.headers.add("Access-Control-Allow-Origin", "*")  # 允许访问该资源的外域 URL。*允许来自任何域的请求
    return (temp)






def avatar_ClearHistory():


    try:
        # 指定保存到的文件路径
        file_path = './messageForGpt.json'
        # 将字典变量保存到JSON文件中
        messageForGpt = []
        with open(file_path, 'w') as json_file:
            json.dump(messageForGpt, json_file)

    
        temp = jsonify(1)
    except:
        temp = jsonify(0)
    temp.headers.add("Access-Control-Allow-Origin", "*")  # 允许访问该资源的外域 URL。*允许来自任何域的请求
    return (temp)

