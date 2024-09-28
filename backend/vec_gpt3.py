import requests
import json
import os



def get_embeddings_byGPT3(text: str) -> dict:

    api_key = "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"
    url = "https://api.openai.com/v1/embeddings"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    data = {
        "input": text,
        "model": "text-embedding-3-small"
    }
    
    response = requests.post(url, headers=headers, data=json.dumps(data))
    
    if response.status_code == 200:

        temp = response.json()
        ebd = temp["data"][0]["embedding"]
        # print(len(ebd)) # 1536
        return ebd
    else:
        raise Exception(f"Error: {response.status_code} - {response.text}")

# 示例使用
if __name__ == "__main__":
     #os.getenv("OPENAI_API_KEY")  # 从环境变量中获取API密钥
    text_input = "Your text string goes here"
    
    try:
        embeddings = get_embeddings_byGPT3(text_input)
        print(embeddings)
        print(type(embeddings))
    except Exception as e:
        print(e)