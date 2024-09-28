from deep_translator import GoogleTranslator

def translate_ja_to_en(ifUse,text):
    if(ifUse):
        translator = GoogleTranslator(source='ja', target='en')
        translation = translator.translate(text)
        return translation
    else:
        print("no translation")
        return(text)



if __name__ == '__main__':
    # 示例使用
    japanese_text = "2019年1月、私は幼馴染のsjxの家に一泊しました。その時は楽しくて、子供の頃に読んだ本を一緒に読むことができました。"
    english_text = translate_ja_to_en(japanese_text)
    print(english_text)