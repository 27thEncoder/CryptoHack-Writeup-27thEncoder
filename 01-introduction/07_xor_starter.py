# Challenge 7 
print('CHallenge 7')

text = 'label'
key = 13

def converter(text, key):
    results = []

    for letter in text:
        ASCII = ord(letter)
        dec_num = ASCII ^ key
        dec_let = chr(dec_num)
        results.append(dec_let)

    return results

list = converter(text, key)
print(list)
