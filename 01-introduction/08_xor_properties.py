# Challenge 8
byte_ofkey1_and_key2 = bytes.fromhex('37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e')

byte_of_key2_key3 = bytes.fromhex('c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1')

byte_of_flag_key1_key2_key3 = bytes.fromhex('04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf')


key2list = []
key3list = []
flaglist = []

byteKey1 = bytes.fromhex('a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313')

def key2ret(byteKey1, byte_ofkey1_and_key2):
    for x,y in zip(byteKey1,byte_ofkey1_and_key2):
        key2list.append(x ^ y)

key2ret(byteKey1,byte_ofkey1_and_key2)

byteKey2 = bytes(key2list) # Byteof key 2

def key3ret(byteKey2, byte_of_key2_key3):

    for x,y in zip(byteKey2,byte_of_key2_key3):
        key3list.append(x ^ y)

key3ret(byteKey2,byte_of_key2_key3)

byteKey3 = bytes(key3list) # byte of 3

def flagret(byteKey1, byteKey2, byteKey3 ,byte_of_flag_key1_key2_key3):

    for w,x,y,z in zip(byteKey1,byteKey2,
byteKey3,byte_of_flag_key1_key2_key3):
        flaglist.append(x ^ y ^ z ^ w)

flagret(byteKey1, byteKey2, byteKey3 ,byte_of_flag_key1_key2_key3)

flag = bytes(flaglist)

answer = flag.decode()

print(answer)








