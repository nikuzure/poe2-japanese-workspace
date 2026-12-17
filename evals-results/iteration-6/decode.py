"""トレードの検索URLに入っている条件を表示する: python decode.py "<URL>" """
import sys,base64,zlib,json
sys.stdout.reconfigure(encoding='utf-8')
x=sys.argv[1].rstrip('/').split('/')[-1]
b=base64.urlsafe_b64decode(x+'='*(-len(x)%4))
out=zlib.decompressobj(31).decompress(b) if b[:2]==b'\x1f\x8b' else b
try: print(json.dumps(json.loads(out),ensure_ascii=False,indent=1))
except Exception: print('JSONとして読めない（末尾が欠けている可能性）:',out.decode('utf-8','replace'))
