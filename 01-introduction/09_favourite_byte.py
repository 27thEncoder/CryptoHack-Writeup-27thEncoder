bytebis = bytes.fromhex('73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d')


def converter(bytebis, key):
    results = []

    for byte in bytebis:
        dec_num = byte ^ key
        dec_let = chr(dec_num)
        results.append(dec_let)

    return results

for key in range(0,256):

    list = converter(bytebis, key)
    text = "".join(converter(bytebis, key))
    if "crypto{" in text:
        print(text)