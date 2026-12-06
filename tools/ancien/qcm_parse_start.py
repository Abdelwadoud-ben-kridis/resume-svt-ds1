import pdfplumber, re, json
pdf=pdfplumber.open('ex.pdf')
COLS=[(50,305),(305,570)]
lines=[]  # stream
imgs=[]
for pi in range(3,40):
    p=pdf.pages[pi]
    ws=[w for w in p.extract_words(extra_attrs=['fontname','size']) if 28<w['top']<805]
    for ci,(a,b) in enumerate(COLS):
        cw=[w for w in ws if a<=w['x0']<b]
        cw.sort(key=lambda w:(round(w['top']),w['x0']))
        L=[]
        for w in cw:
            if L and abs(L[-1]['top']-w['top'])<3: L[-1]['w'].append(w)
            else: L.append({'top':w['top'],'w':[w]})
        for l in L:
            l['bottom']=max(w['bottom'] for w in l['w']); l['page']=pi; l['col']=ci
            l['text']=' '.join(w['text'] for w in sorted(l['w'],key=lambda w:w['x0']))
            l['bold0']='Bold' in l['w'][0]['fontname']; l['size']=l['w'][0]['size']
            lines.append(l)
        for im in p.images:
            if a<=im['x0']<b and im['top']>28: imgs.append({'page':pi,'col':ci,'top':im['top'],'bottom':im['bottom'],'x0':im['x0'],'x1':im['x1']})
# split
Q={};cur=None
for l in lines:
    m=re.match(r'QCM (\d+)$',l['text'].split('  ')[0]) if l['bold0'] else None
    m=re.match(r'QCM (\d+)\b',l['text']) if l['bold0'] else None
    if m and l['size']>=9.5:
        cur=int(m.group(1)); Q[cur]={'n':cur,'lines':[l],'code':l['text'].split()[-1]}
    elif cur is not None:
        Q[cur]['lines'].append(l)
print(len(Q), min(Q), max(Q))
miss=[i for i in range(1,100) if i not in Q]
print(miss[:40])
for l in lines:
    if 'QCM' in l['text'] and l['page']==4: print(l['col'],round(l['top']),l['bold0'],l['size'],l['text'][:60])
