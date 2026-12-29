#!/bin/bash
# index.html 자바스크립트 문법 검사 (문제 없으면 ok)
cd "$(dirname "$0")/.."; python3 -c "
import re;s=open('index.html').read();open('/tmp/_x.js','w').write(max(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S),key=len))" && node --check /tmp/_x.js && echo ok
