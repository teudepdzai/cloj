#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiem tra cham diem subtask + file I/O cho 1193-1196 (full + partial + nofile)."""
import json
import time
import pymysql

DB = dict(host="localhost", user="oj_app", password="12345", database="onlinejudge",
          charset="utf8mb4", autocommit=True)

FULL = {}
FULL[1193] = r'''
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
FULL[1194] = r'''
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
FULL[1195] = r'''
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
FULL[1196] = r'''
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

PARTIAL = {}
# 1193: chi xu ly N <= 2e9 (subtask 1)
PARTIAL[1193] = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    freopen("TONG.INP","r",stdin);
    freopen("TONG.OUT","w",stdout);
    long long n=0; if(!(cin>>n)) return 0;
    long long sum=0;
    while(n>0){ int d=n%10; if(d%2==1) sum+=d; n/=10; }
    cout<<sum<<"\n";
    return 0;
}
'''
# 1194: chi dung cho c <= 1000 (subtask 1+2)
PARTIAL[1194] = r'''
#include <bits/stdc++.h>
using namespace std;
int main(){
    freopen("TICH.INP","r",stdin);
    freopen("TICH.OUT","w",stdout);
    int a,b,c; if(!(cin>>a>>b>>c)) return 0;
    if(c>1000){ cout<<0<<"\n"; return 0; }
    int r = 1 % c;
    for(int i=a;i<=b;i++) r = (int)((long long)r * (i % c) % c);
    cout<<r<<"\n";
    return 0;
}
'''
# 1195: chi dung cho n <= 500 (subtask 1+2)
PARTIAL[1195] = r'''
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
    if(n>500) cout<<-1<<"\n";
    else cout<<mx<<"\n";
    return 0;
}
'''
# 1196: chi dung cho n <= 500 (subtask 1+2)
PARTIAL[1196] = r'''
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
    if(n>500) cout<<-1<<"\n";
    else cout<<ans<<"\n";
    return 0;
}
'''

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

EXPECT_SUB_COUNTS = {1193: 2, 1194: 3, 1195: 3, 1196: 3}
EXPECT_SUB_SCORES = {1193: [50, 50], 1194: [30, 30, 40], 1195: [30, 30, 40], 1196: [30, 30, 40]}
EXPECT_CASE_COUNTS = {1193: [25, 25], 1194: [20, 11, 19], 1195: [12, 15, 23], 1196: [9, 20, 21]}


def main():
    conn = pymysql.connect(**DB)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*), IFNULL(MAX(id),0) FROM solution WHERE problem_id BETWEEN 1193 AND 1196")
        print("existing rows for 1193-1196:", cur.fetchone())
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
        baseline = cur.fetchall()
        print("problem counters baseline:", baseline)

    tests = []
    for pid in (1193, 1194, 1195, 1196):
        tests.append((pid, FULL[pid], "FULL", True, 100, "50/50"))
    tests.append((1193, PARTIAL[1193], "PARTIAL", False, 50, "25/50"))
    tests.append((1194, PARTIAL[1194], "PARTIAL", False, 60, "31/50"))
    tests.append((1195, PARTIAL[1195], "PARTIAL", False, 60, "27/50"))
    tests.append((1196, PARTIAL[1196], "PARTIAL", False, 60, "29/50"))
    tests.append((1193, NOFILE_1193, "NOFILE", False, 0, "0/50"))

    inserted = []
    conn.autocommit(True)
    with conn.cursor() as cur:
        for pid, src, kind, expect_ac, exp_score, exp_pass in tests:
            cur.execute(
                "INSERT INTO solution (problem_id,time,memory,created_at,source,result,language,contest_id,status,code_length,created_by) "
                "VALUES (%s,0,0,NOW(),%s,0,1,10,0,%s,1)",
                (pid, src, len(src)))
            sid = cur.lastrowid
            inserted.append((sid, pid, kind, expect_ac, exp_score, exp_pass))
            print("inserted", sid, pid, kind)
        conn.commit()

    pending = {sid: (pid, kind, expect_ac, exp_score, exp_pass)
               for sid, pid, kind, expect_ac, exp_score, exp_pass in inserted}
    results = {}
    deadline = time.time() + 180
    while pending and time.time() < deadline:
        time.sleep(1)
        with conn.cursor() as cur:
            for sid in list(pending):
                cur.execute("SELECT result,score,pass_info FROM solution WHERE id=%s", (sid,))
                r = cur.fetchone()
                if r and r[0] > 3:
                    results[sid] = r
                    pending.pop(sid)
        conn.commit()

    ok = True
    def check(cond, msg):
        nonlocal ok
        print(("  OK  " if cond else "  FAIL") + " " + msg)
        if not cond:
            ok = False

    for sid, pid, kind, expect_ac, exp_score, exp_pass in inserted:
        r = results.get(sid)
        check(r is not None, f"solution {sid} pid={pid} {kind} judged (timeout?)")
        if not r:
            continue
        result, score, pass_info = int(r[0]), int(r[1]), r[2]
        print(f"  -> result={result} score={score} pass_info={pass_info} (expect ac={expect_ac} score={exp_score} pass={exp_pass})")
        check(score == exp_score, f"score {score} == {exp_score}")
        check(pass_info == exp_pass, f"pass_info {pass_info!r} == {exp_pass!r}")
        if expect_ac:
            check(result == 4, f"result {result} == AC(4)")
        else:
            check(result != 4, f"result {result} != AC(4)")

        with conn.cursor() as cur:
            cur.execute("SELECT run_info FROM solution_info WHERE solution_id=%s", (sid,))
            row = cur.fetchone()
        check(row is not None and bool(row[0]), "solution_info exists")
        if row and row[0]:
            try:
                data = json.loads(row[0])
            except Exception as e:
                check(False, f"run_info valid JSON ({e})")
                continue
            subs = data.get("subtasks", [])
            check(len(subs) == EXPECT_SUB_COUNTS[pid], f"subtask count {len(subs)} == {EXPECT_SUB_COUNTS[pid]}")
            scores = [int(s.get("score", -1)) for s in subs]
            check(scores == EXPECT_SUB_SCORES[pid], f"subtask scores {scores} == {EXPECT_SUB_SCORES[pid]}")
            if expect_ac:
                counts = [len(s.get("cases", [])) for s in subs]
                check(counts == EXPECT_CASE_COUNTS[pid], f"case counts {counts} == {EXPECT_CASE_COUNTS[pid]}")
                all_ac = all(c.get("verdict") == 4 for s in subs for c in s.get("cases", []))
                total_cases = sum(counts)
                check(total_cases == 50 and all_ac, f"all {total_cases} cases AC")
            else:
                if kind == "NOFILE":
                    check(all(any(c.get("verdict") != 4 for c in s.get("cases", [])) for s in subs),
                          "all subtasks fail when no .OUT file (WA)")
                else:
                    # full passed subtasks should be AC; failed subtask has failure
                    passed_subs = int(exp_score == 60 and 2 or exp_score == 50 and 1 or 0)
                    for si in range(len(subs)):
                        cases = subs[si].get("cases", [])
                        if si < passed_subs:
                            check(len(cases) > 0 and all(c.get("verdict") == 4 for c in cases),
                                  f"subtask {si+1} all AC ({len(cases)} cases)")
                        elif si == passed_subs:
                            check(len(cases) > 0 and any(c.get("verdict") != 4 for c in cases),
                                  f"subtask {si+1} has failure")
                        else:
                            check(True, f"subtask {si+1} not reached/expected after failure")

    # Cleanup
    with conn.cursor() as cur:
        ids = [sid for sid, *_ in inserted]
        fmt = ",".join(["%s"] * len(ids))
        cur.execute(f"DELETE FROM solution_info WHERE solution_id IN ({fmt})", ids)
        cur.execute(f"DELETE FROM solution WHERE id IN ({fmt})", ids)
        for p in baseline:
            cur.execute("UPDATE problem SET solved=%s, submit=%s, accepted=%s WHERE id=%s",
                        (p[1], p[2], p[3], p[0]))
        cur.execute("SELECT COUNT(*) FROM solution WHERE problem_id BETWEEN 1193 AND 1196")
        print("after cleanup rows for 1193-1196:", cur.fetchone()[0])
        cur.execute("SELECT id,solved,submit,accepted FROM problem WHERE id BETWEEN 1193 AND 1196 ORDER BY id")
        print("problem counters after cleanup:", cur.fetchall())
        cur.execute("SELECT COUNT(*) FROM solution_info si LEFT JOIN solution s ON s.id=si.solution_id WHERE s.id IS NULL")
        print("orphan solution_info:", cur.fetchone()[0])
        conn.commit()
    conn.close()
    print("RESULT:", "PASS" if ok else "FAIL")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
