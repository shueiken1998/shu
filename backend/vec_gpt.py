from transformers import GPT2Tokenizer, GPT2Model
from openai import OpenAI



client = OpenAI()
response = client.embeddings.create(
    input="Your text string goes here",
    model="text-embedding-3-small"
)
print(response.data[0].embedding)



def gpt_text_to_vector(text):

    print(text)

    # Initialize the tokenizer
    tokenizer = GPT2Tokenizer.from_pretrained('gpt2')

    # Initialize the model
    model = GPT2Model.from_pretrained('gpt2')

    # Text preprocessing

    # Tokenize the text
    input_ids = tokenizer.encode(text, return_tensors='pt')

    # Get the embeddings
    embeddings = model(input_ids)
    # print(embeddings)
    outputs = embeddings
    last_hidden_state = outputs[0]  # The last hidden-state is the first element of the output tuple

    # 在这个 `last_hidden_state` tensor 中, `batch_size` 是批处理中句子的数量, 
    # `sequence_len` 是每句话的长度（在批处理中所有句子的最大长度）, 
    # `hidden_dims` 是模型的隐藏层大小,也就是你的词嵌入的纬度。
    
    # 如果你想获取第一句话的所有词的向量,可以这样做
    first_sentence_vectors = last_hidden_state[0]

    # 如果你想获取第一句话的第一个词的向量,可以这样做
    first_word_vector_of_first_sentence = last_hidden_state[0][0].tolist()

    # 通常来说,我们会用一些策略来构建整个句子的一个向量,
    # 比如，我们可以简单地对所有单词的向量取平均，得到整个句子的向量表示
    average_vector_of_first_sentence = last_hidden_state[0].mean(dim=0).tolist()

    # print(average_vector_of_first_sentence)
    # print(len(average_vector_of_first_sentence))
    # print(type(average_vector_of_first_sentence))

    return(average_vector_of_first_sentence)
    # return(first_word_vector_of_first_sentence)