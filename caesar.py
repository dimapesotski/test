ru_low = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
ru_up = 'АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
en_low = 'abcdefghijklmnopqrstuvwxyz'
en_up = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

lang = input('ru or en? ')

text = input('print text here: ')

k = input('sdvig? ')

answer = ''

def code_ru(text, k, answer):

    for i in range(len(text)):
        if text[i] in ru_up:
            x = (ru_up.find(text[i]) + int(k))
            if x > 31:
                x = x - 32
            answer += ru_up[x]
        elif text[i] in ru_low:
            x = (ru_low.find(text[i]) + int(k))
            if x > 31:
                x = x - 32
            answer += ru_low[x]
        elif text[i] not in ru_up and text[i] not in ru_low:
            answer += text[i]    
    print(answer)

def code_en(text, k, answer):
    
    for i in range(len(text)):
        if text[i] in en_up:
            x = (en_up.find(text[i]) + int(k))
            if x > 25:
                x = x - 26
            answer += en_up[x]
        elif text[i] in en_low:
            x = (en_low.find(text[i]) + int(k))
            if x > 25:
                x = x - 26
            answer += en_low[x]
        elif text[i] not in en_up and text[i] not in en_low:
            answer += text[i]    
    print(answer)

def uncode_ru(text, k, answer):

    for i in range(len(text)):
        if text[i] in ru_up:
            x = (ru_up.find(text[i]) - int(k))
            answer += ru_up[x]
        elif text[i] in ru_low:
            x = (ru_low.find(text[i]) - int(k))
            answer += ru_low[x]
        elif text[i] not in ru_up and text[i] not in ru_low:
            answer += text[i]    
    print(answer)

def uncode_en(text, k, answer):
    
    for i in range(len(text)):
        if text[i] in en_up:
            x = (en_up.find(text[i]) - int(k))
            answer += en_up[x]
        elif text[i] in en_low:
            x = (en_low.find(text[i]) - int(k))
            answer += en_low[x]
        elif text[i] not in en_up and text[i] not in en_low:
            answer += text[i]    
    print(answer)

todo = input("What to do? ")

if todo == 'code' and lang == 'ru':
    code_ru(text, k, answer)
elif todo == 'code' and lang == 'en':
    code_en(text, k, answer)    
elif todo == 'uncode' and lang == 'ru':
    uncode_ru(text, k, answer)
elif todo == 'uncode' and lang == 'en':
    uncode_en(text, k, answer)