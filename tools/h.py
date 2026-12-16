def cyrb53(s,seed=0):
    M=0xffffffff
    h1=(0xdeadbeef^seed)&M;h2=(0x41c6ce57^seed)&M
    b=s.encode('utf-16-le')
    for i in range(0,len(b),2):
        ch=b[i]|(b[i+1]<<8)
        h1=((h1^ch)*2654435761)&M
        h2=((h2^ch)*1597334677)&M
    h1=((h1^(h1>>16))*2246822507)&M
    h1^=((h2^(h2>>13))*3266489909)&M
    h2=((h2^(h2>>16))*2246822507)&M
    h2^=((h1^(h1>>13))*3266489909)&M
    return 4294967296*(2097151&h2)+h1
def b36(n):
    d='0123456789abcdefghijklmnopqrstuvwxyz';o=''
    while n: n,r=divmod(n,36);o=d[r]+o
    return o or '0'
def key(lang,text): return ('z' if lang=='zh' else 'e')+b36(cyrb53(text))
if __name__=='__main__':
    for t in ['你好！','Hello!','Wi-Fi密码是多少？','𠀀a']: print(t,key('zh',t))
