from pathlib import Path
from openai import OpenAI
import os
from avatar_miniSQL import *
import time
import hashlib

minisql = MiniSQL("chatgpt_memory")

os.environ["OPENAI_API_KEY"] = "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"

OpenAI.api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI()





def text_to_md5(text):
    # MD5ハッシュオブジェクトを作成
    md5_hasher = hashlib.md5()
    
    # ハッシュオブジェクトを更新（バイト型にエンコードする必要があります）
    md5_hasher.update(text.encode('utf-8'))
    
    # 16進数のMD5文字列を取得
    md5_hex = md5_hasher.hexdigest()
    
    return md5_hex


def useVoice(text):

    id = text_to_md5(text)
    file_path = "/home/lighthouse/code_here/avatar_shu/backend/temp/" + str(id) + ".mp3"
    with client.audio.speech.with_streaming_response.create(
        model="tts-1",
        voice="nova",
        input=text
    ) as response:
        response.stream_to_file(file_path)

    
    filename = "demo-shu/memory/voice/"+str(id)+ ".mp3"

    minisql.uploadFromFilename(filename,file_path) 
    url = minisql.public_make_blob_public(filename)   
    return(url)


if __name__ == "__main__":


    text = "hi there~!"
    print(useVoice(text))

