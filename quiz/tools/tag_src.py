#!/usr/bin/env python3
"""為每個選項標註來源 gloss[i].src：
   notes  = 該選項（德文）逐字出現在該主題的筆記檔（含同資料夾 data*.js）
   extra  = 不在筆記中（AI/網路補充，或錯誤形式）
   wrong  = 錯誤選項且不在筆記中（刻意設計的干擾項）
並寫入每題 srcq = 正解是否出現在筆記（true/false）。可重複執行。"""
import json,re,html,os,glob,sys
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Q=os.path.join(ROOT,'quiz','data')
def norm(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).lower()
isde=lambda s: not re.search(r'[㐀-鿿＀-￯]',s)
topics=json.load(open(os.path.join(Q,'topics.json')))['topics']
stat={}
for t in topics:
    p=os.path.join(ROOT,t['source'])
    if not os.path.exists(p): stat[t['id']]='no-source-file'; continue
    d=os.path.dirname(p); txt=norm(open(p,encoding='utf-8',errors='ignore').read())
    base=os.path.splitext(p)[0]
    cands=glob.glob(base+'_data.js')
    if t['id'] in('mt-vok',): cands+=glob.glob(d+'/data_*.js')
    if t['id']=='ws-wf': cands+=glob.glob(d+'/*.js')
    for c in cands: txt+=' '+norm(open(c,encoding='utf-8',errors='ignore').read())
    f=os.path.join(Q,t['id']+'.json'); data=json.load(open(f)); qs=data if isinstance(data,list) else data['questions']
    n=0
    for q in qs:
        for i,o in enumerate(q['opts']):
            g=q['gloss'][i]
            if not isde(o): g.pop('src',None); continue
            hit=re.search(r'(?<![\wäöüß])'+re.escape(norm(o))+r'(?![\wäöüß])',txt) is not None
            g['src']='notes' if hit else ('extra' if i==q['ans'] else 'wrong')
        q['srcq']=bool(q['gloss'][q['ans']].get('src')=='notes' or not isde(q['opts'][q['ans']]))
        n+=q['srcq']
    json.dump(data,open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    stat[t['id']]=f'{n}/{len(qs)} 題正解可在筆記找到'
for k,v in stat.items(): print(k,v)
