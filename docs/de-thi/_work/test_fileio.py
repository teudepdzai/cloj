#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test nop bai dung file I/O (TONG/TICH/BUS/ROBOT) va 1 bai sai (stdin/stdout)."""
import json
import sys
import time
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge",
          charset="utf8mb4", autocommit=True)

CPP = {}
CPP[1193] = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    freopen("TONG.INP","r",stdin);
    freopen("TONG.OUT","w",stdout);
    string s; if(!(cin>>s)) return 0;
    long long sum=0;
    for(char ch: s) if((ch-'0')%2==1) sum+=ch-'0';
    cout<<sum<<"\n";
    return 0;
}
'''
CPP[1194] = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    freopen("TICH.INP","r",stdin);
    freopen("TICH.OUT","w",stdout);
    long long a,b,c; if(!(cin>>a>>b>>c)) return 0;
    long long r = 1 % c;
    for(long long i=a;i<=b;i++) r = (long long)((__int128)r * (i % c) % c);
    cout<<r<<"\n";
    return 0;
}
'''
CPP[1195] = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    freopen("BUS.INP","r",stdin);
    freopen("BUS.OUT","w",stdout);
    int n; long long h; if(!(cin>>n>>h)) return 0;
    long long cur=h, mx=h;
    for(int i=2;i<=n-1;i++){
        long long a,b; cin>>a>>b;
        cur = cur - a + b;
        mx = max(mx, cur);
    }
    cout<<mx<<"\n";
    return 0;
}
'''
CPP[1196] = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    freopen("ROBOT.INP","r",stdin);
    freopen("ROBOT.OUT","w",stdout);
    long long n,d; if(!(cin>>n>>d)) return 0;
    vector<long long> v(n+1);
    for(int i=1;i<=n;i++) cin>>v[i];
    long long ans=0;
    for(int i=1;i<=n;i++) for(int j=1;j<i;j++){
        __int128 lhs=(__int128)(i-j)*v[i]*v[j];
        __int128 rhs=(__int128)d*(v[i]-v[j]);
        if(rhs>0 && lhs<rhs) ans++;
    }
    cout<<ans<<"\n";
    return 0;
}
'''
# Bai sai: doc/ghi stdin/stdout (khong dung file) -> phai khong duoc AC
NOFILE_1193 = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    string s; if(!(cin>>s)) return 0;
    long long sum=0;
    for(char ch: s) if((ch-'0')%2==1) sum+=ch-'0';
    cout<<sum<<"\n";
    return 0;
}
'''

def cleanup(conn, ids):
    with conn.cursor() as cur:
        if ids:
            fmt = ",".join(["%s"] * len(ids))
            cur.execute(f"DELETE FROM solution_info WHERE solution_id IN ({fmt})", ids)
            cur.execute(f"DELETE FROM solution WHERE id IN ({fmt})", ids)
        for pid in (1193, 1194, 1195, 1196):
            cur.execute("UPDATE problem SET submit=0, accepted=0 WHERE id=%s", (pid,))
        print("cleaned:", ids)

def main():
    conn = pymysql.connect(**DB)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM solution WHERE problem_id BETWEEN 1193 AND 1196")
        print("existing solution rows for 1193-1196:", cur.fetchone()[0])
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
        print("problem counters before:", cur.fetchall())
        cur.execute("SELECT * FROM user WHERE id=1")
        row = cur.fetchone()
        print("user 1 columns:", cur.description and [d[0] for d in cur.description])
        print("user 1 counters before:", row)
        cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        print("orphan solution_info before:", cur.fetchone()[0])
        cur.execute("SELECT COUNT(*) FROM contest_user WHERE contest_id=10")
        print("contest_user rows before:", cur.fetchone()[0])

    tests = [(1193, CPP[1193], "TONG file I/O", True),
             (1194, CPP[1194], "TICH file I/O", True),
             (1195, CPP[1195], "BUS file I/O", True),
             (1196, CPP[1196], "ROBOT file I/O", True),
             (1193, NOFILE_1193, "TONG stdin/stdout (phai FAIL)", False)]

    ids = []
    with conn.cursor() as cur:
        for pid, src, label, expect_ac in tests:
            cur.execute(
                "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
                "VALUES (%s,0,0,NOW(),%s,0,1,10,0,%s,1)",
                (pid, src, len(src)))
            sid = cur.lastrowid
            ids.append((sid, pid, label, expect_ac))
            print("inserted", sid, pid, label)

    deadline = time.time() + 120
    pending = {sid: (pid, label, expect_ac) for sid, pid, label, expect_ac in ids}
    results = {}
    while pending and time.time() < deadline:
        time.sleep(1)
        with conn.cursor() as cur:
            for sid in list(pending):
                cur.execute("SELECT result,time,memory,score,pass_info,judge,judgetime FROM solution WHERE id=%s", (sid,))
                r = cur.fetchone()
                if r and r[0] > 1 and r[0] != 3:  # not waiting/judging
                    results[sid] = r
                    pending.pop(sid)
    for sid, pid, label, expect_ac in ids:
        r = results.get(sid)
        print(f"solution {sid} pid={pid} [{label}] -> result={r[0] if r else None} time={r[1] if r else None} mem={r[2] if r else None} score={r[3] if r else None} pass={r[4] if r else None}")
        with conn.cursor() as cur:
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            ri = cur.fetchone()
            if ri:
                try:
                    j = json.loads(ri[0])
                    s0 = j.get('subtasks', [{}])[0]
                    cases = s0.get('cases', [])
                    print("   cases:", len(cases), "first:", cases[0] if cases else None)
                except Exception as e:
                    print("   run_info parse error:", e, str(ri[0])[:200])

    if "--keep" not in sys.argv:
        cleanup(conn, [sid for sid, *_ in ids])
        with conn.cursor() as cur:
            cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
            print("problem counters after cleanup:", cur.fetchall())
            cur.execute("SELECT * FROM user WHERE id=1")
            print("user 1 counters after cleanup:", cur.fetchone())
    conn.close()

if __name__ == "__main__":
    main()
