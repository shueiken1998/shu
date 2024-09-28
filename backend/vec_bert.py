from transformers import BertTokenizer, BertModel
import torch
import time
# from vec_tools import *



def bert_text_to_vector(text):
    t1 = time.time()

    # 事前学習済みのBERTモデルとトークナイザーをロード(加载预训练的BERT模型和分词器)
    tokenizer = BertTokenizer.from_pretrained('bert-base-uncased') # 'bert-base-uncased'
    # model_name = "cl-tohoku/bert-large-japanese"
    model = BertModel.from_pretrained('bert-base-uncased')

    # トークン化し、特別なトークンを追加してモデル入力のテンソル形式に変換(分词，添加特殊标记并转化为模型输入的tensor格式)
    tokens = tokenizer.encode(text, add_special_tokens=True)
    input_ids = torch.tensor([tokens])

    # BERTモデルの出力を取得(获取BERT模型的输出)
    with torch.no_grad():
        outputs = model(input_ids)
        last_hidden_states = outputs.last_hidden_state

    # 最初のトークンの出力ベクトルを文全体のベクトル表現として取得(取出第一个token的输出向量作为整个句子的向量表示)
    vector = last_hidden_states[0][0].numpy()
    t2 = time.time()
    # print(f"Succeed in {round(t2 - t1, 4)} seconds!")
    return vector




def bert_text_to_vector_jp_old(text):
    t1 = time.time()

    # 事前学習済みのBERTモデルとトークナイザーをロード(加载预训练的BERT模型和分词器)
    tokenizer = BertTokenizer.from_pretrained("cl-tohoku/bert-large-japanese") 
    model = BertModel.from_pretrained('cl-tohoku/bert-large-japanese')  # bert-base-uncased

    # トークン化し、特殊トークンを追加してモデル入力のテンソル形式に変換(分词，添加特殊标记并转化为模型输入的tensor格式)
    tokens = tokenizer.encode(text, add_special_tokens=True)
    input_ids = torch.tensor([tokens])

    # BERTモデルの出力を取得(获取BERT模型的输出)
    with torch.no_grad():
        outputs = model(input_ids)
        last_hidden_states = outputs.last_hidden_state

    # 最初のトークンの出力ベクトルを文全体のベクトル表現として取り出す(取出第一个token的输出向量作为整个句子的向量表示)
    vector = last_hidden_states[0][0].numpy()
    t2 = time.time()
    # print(f"Succeed in {round(t2 - t1, 4)} seconds!")
    return vector



def bert_text_to_vector_jp(sentence):
    # 加载BERT的日语 tokenizer 和模型
    tokenizer = BertTokenizer.from_pretrained('cl-tohoku/bert-base-japanese')
    model = BertModel.from_pretrained('cl-tohoku/bert-base-japanese')

    # 将输入句子处理为模型需要的格式
    inputs = tokenizer(sentence, return_tensors='pt', padding=True, truncation=True, max_length=512)

    # 使用模型计算输出
    with torch.no_grad():
        outputs = model(**inputs)

    # 输出是一个元组，第二个元素是最后一层的隐藏状态
    hidden_states = outputs.last_hidden_state

    # 可以使用[CLS]标记的隐藏状态作为句子的向量表示
    sentence_vector = hidden_states[0][0].numpy()  # 转换为NumPy数组

    return sentence_vector



def bert_text_to_vector_2(text):

    print(text)

    # 事前学習済みモデルとトークナイザーをロード(加载预训练模型和分词器)
    model_name = "bert-base-uncased"
    model = BertModel.from_pretrained(model_name)
    tokenizer = BertTokenizer.from_pretrained(model_name)

    # テキストを処理してエンコード(处理文本并编码)
    input_ids = tokenizer.encode(text, add_special_tokens=True)

    # 入力をテンソルに変換(将输入转换为张量)
    input_ids_tensor = torch.tensor([input_ids])
    outputs = model(input_ids_tensor)

    # 特徴ベクトルを抽出(提取特征向量)
    last_hidden_state = outputs.last_hidden_state.detach().numpy()[0][0]

    return(last_hidden_state)



def bert_sentence_to_vec(
        sentence, 
        # model_name="bert-base-uncased", 
        model_name = "bert-base-multilingual-cased",
        device="cpu"
    ):
    # 事前学習済みのBERTモデルを使用(使用预训练的 BERT 模型)
    tokenizer = BertTokenizer.from_pretrained(model_name)
    model = BertModel.from_pretrained(model_name)
    model = model.to(device)

    # 入力文をエンコード(将输入的句子编码)
    inputs = tokenizer(sentence, return_tensors="pt", padding=True, truncation=True, max_length=512).to(device)

    # モデルの出力を取得(得到模型的输出)
    outputs = model(**inputs)

    #  [CLS]トークンの埋め込みを取得して文全体の埋め込みを表す, shape: [batch_size,(获取[CLS]标记的嵌入来代表整个句子的嵌入, shape: [batch_size, hidden_size])
    sentence_embedding = outputs.last_hidden_state[:, 0, :].detach().cpu().numpy()

    # Pythonリストに変換(转换为python list)
    sentence_embedding = sentence_embedding.tolist()

    return sentence_embedding[0]








if __name__ == "__main__":

    # 関数を呼び出してテキストをベクトルに変換(调用函数将文本转化为向量)
    # 

    # data_list = [vector1,vector2]
    # compare_similarity(data_list)

    # print(vector1)


    
    text1 = "友人のケアのおかげで、2日で治ったので驚きました。"
    text2 = "Hello, how are you?   "
    vector1 = bert_text_to_vector_jp(text1).tolist()

    vector2 = bert_text_to_vector_2(text2)
    
    print(len(vector1)) # jp:1024
    print(len(vector2)) # en:768
    # pass