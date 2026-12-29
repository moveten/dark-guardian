"""패치노트 맨 위에 항목을 넣고 HANDOFF.md '최근 작업' 맨 위에 한 줄을 넣는다.
from note import note; note('0.8.0.1239','제목','■ 분류\n  - 변경: …','인계 메모 한두 문장')"""
import datetime,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); M='<!-- 최근 작업 -->\n'
def note(v,title,body,hand):
    d=datetime.datetime.utcnow()+datetime.timedelta(hours=9); B='='*30; p=os.path.join(R,'patchnotes.txt'); s=open(p).read(); open(p,'w').write(f"{B}\nv{v}  ({d.month}/{d.day})  {title}\n{B}\n{body.strip(chr(10))}\n\n"+s)
    p=os.path.join(R,'HANDOFF.md'); s=open(p).read(); assert M in s; open(p,'w').write(s.replace(M,M+f"- **{v} {title}** — {hand.strip()}\n",1))
