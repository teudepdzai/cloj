import re
for path in ['/home/judge/onlinejudge/docs/de-thi/_work/prefix_meta.py',
             '/home/judge/onlinejudge/docs/de-thi/_work/mang2c_meta.py']:
    s = open(path, encoding='utf-8').read()
    s = re.sub(r'"time_limit": (500|1000)', '"time_limit": 1', s)
    open(path, 'w', encoding='utf-8').write(s)
    print(path, 'done')
