#!/bin/bash
# 사용법: bash tools/run.sh <파이썬 시험 파일> [인자]  — 시험용 사본(t_cl.html)을 만들고 http://localhost:8777 에 띄운 뒤 실행, 끝나면 정리
cd "$(dirname "$0")/.."; ROOT=$PWD
python3 - <<'P'
s=open('index.html').read(); a='return Object.assign(h,extra||{}); }\n'; assert a in s, '시험용 구멍을 넣을 자리를 못 찾음'
s=s.replace('env(safe-area-inset-top)','47px').replace('env(safe-area-inset-bottom)','34px')
open('t_cl.html','w').write(s.replace(a,a+'window.__x=s=>eval(s);\n',1))
P
python3 -m http.server 8777 >/dev/null 2>&1 & P=$!; sleep 1; timeout 300 python3 "$@"; kill $P; rm -f "$ROOT/t_cl.html"
