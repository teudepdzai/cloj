import glob
for f in sorted(glob.glob('/var/lib/php/sessions/sess_*')):
    print('====', f)
    try:
        print(open(f).read())
    except Exception as e:
        print(e)
