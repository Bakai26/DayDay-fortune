#!/usr/bin/env python3
"""Add one Instagram post to the website blog (https://masteryeungfengshui.pages.dev/blog).
The site reads blog/posts.json from the main branch, so pushing this file publishes the article within about 5 minutes.

python3 blog/add.py --slug rat-2027 --date 2026-12-08 --series 12生肖 --title "..." --desc "..." \
  --image posts/2026-12-08-rat-2027.jpg --ig-id 181... --ig-url https://www.instagram.com/p/.../ --caption posts/2026-12-08-rat-2027-ig.txt
"""
import argparse,json,os,re
HERE=os.path.dirname(os.path.abspath(__file__));F=os.path.join(HERE,'posts.json')
DROP=re.compile(r'masteryeung|DM\s*師傅|follow|save\s*低|下一集|下一課會|^#',re.I)
def clean(t):
    out=[l.rstrip() for l in t.replace('\r','').split('\n') if not DROP.search(l.strip())]
    return re.sub(r'\n{3,}','\n\n','\n'.join(out)).strip()
def add(slug,date,series,title,desc,image,ig_id,ig_url,caption):
    d=json.load(open(F)) if os.path.exists(F) else []
    if any(p['ig_id']==ig_id for p in d): return False
    base,n=slug,2
    while any(p['slug']==slug for p in d): slug=f'{base}-{n}';n+=1
    d.append(dict(slug=slug,date=date,series=series,title=title,desc=desc,image=image,ig_id=ig_id,ig_url=ig_url,body=clean(caption)))
    d.sort(key=lambda p:p['date'],reverse=True)
    json.dump(d,open(F,'w'),ensure_ascii=False,indent=1);return True
if __name__=='__main__':
    a=argparse.ArgumentParser()
    for k in 'slug date series title desc ig-id caption'.split():a.add_argument('--'+k,required=True)
    a.add_argument('--image',default='');a.add_argument('--ig-url',default='');v=a.parse_args()
    print('added' if add(v.slug,v.date,v.series,v.title,v.desc,v.image,v.ig_id,v.ig_url,open(v.caption).read()) else 'already in blog')
