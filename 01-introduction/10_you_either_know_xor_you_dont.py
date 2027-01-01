bytcpher = bytes.fromhex('0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104')
text = b'crypto{'   #use this hint

byttext = b'myXORkey'*6


wordlist = []

for x,y in zip(bytcpher, byttext):
    dec_num = x ^ y
    dec_let = chr(dec_num)
    wordlist.append(dec_let)

for i in wordlist:
    print(i)