import json,sys
T=json.load(open('tl.json'));print(*[round(T['tl'][a[0]][0]+float(a[1:]),2) if a[0].isalpha() else a for a in sys.argv[1:]])
