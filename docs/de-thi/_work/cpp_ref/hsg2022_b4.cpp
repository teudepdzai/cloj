#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("HCN.INP");
    ofstream fout("HCN.OUT");
    int N, M, K;
    if (!(fin >> N >> M >> K)) return 0;
    vector<pair<int,int>> raw;
    for (int i = 0; i < K; ++i) {
        int r, c; fin >> r >> c; raw.push_back({r, c});
    }
    sort(raw.begin(), raw.end());
    raw.erase(unique(raw.begin(), raw.end()), raw.end());
    if (raw.empty()) { fout << 0 << "\n"; return 0; }
    vector<int> cols;
    cols.reserve(raw.size());
    for (auto &p : raw) cols.push_back(p.second);
    sort(cols.begin(), cols.end());
    cols.erase(unique(cols.begin(), cols.end()), cols.end());
    int C = (int)cols.size();
    vector<pair<int,int>> pts; // row, compressed col
    for (auto &p : raw) {
        int ci = lower_bound(cols.begin(), cols.end(), p.second) - cols.begin();
        pts.push_back({p.first, ci});
    }
    // group by row
    vector<int> gr; // row
    vector<vector<int>> gc;
    for (auto &p : pts) {
        if (gr.empty() || gr.back() != p.first) {
            gr.push_back(p.first);
            gc.push_back({});
        }
        gc.back().push_back(p.second);
    }
    int G = (int)gr.size();
    vector<int> tops;
    tops.push_back(1);
    for (int g = 0; g < G; ++g) {
        long long t = (long long)gr[g] + 1;
        if (t <= N) tops.push_back((int)t);
    }
    long long ans = 0;
    vector<int> cnt(C, 0);
    vector<int> total_width(C, 0);
    for (int top : tops) {
        int start = lower_bound(gr.begin(), gr.end(), top) - gr.begin();
        if (start >= G) continue;
        fill(cnt.begin(), cnt.end(), 0);
        set<int> active;
        multiset<int> wid;
        auto get_width = [&](int ci, int li, int ri) -> int {
            int lc = (li >= 0 ? cols[li] : 0);
            int rc = (ri < C ? cols[ri] : M + 1);
            return rc - lc - 1;
        };
        auto erase_candidate = [&](int ci) {
            if (cnt[ci] == 1) {
                auto it = wid.find(total_width[ci]);
                if (it != wid.end()) wid.erase(it);
            }
        };
        auto add_candidate = [&](int ci) {
            if (cnt[ci] == 1) {
                auto it = active.find(ci);
                int li = -1, ri = C;
                if (it != active.begin()) { auto pit = it; --pit; li = *pit; }
                auto nit = next(it);
                if (nit != active.end()) ri = *nit;
                int w = get_width(ci, li, ri);
                total_width[ci] = w;
                wid.insert(w);
            }
        };
        for (int gi = start; gi < G; ++gi) {
            for (int ci : gc[gi]) {
                if (cnt[ci] == 0) {
                    auto it = active.lower_bound(ci);
                    int ri = (it == active.end() ? C : *it);
                    int li = -1;
                    if (it != active.begin()) { auto pit = it; --pit; li = *pit; }
                    // Removing candidates of neighbors before modifying active
                    if (li >= 0) erase_candidate(li);
                    if (ri < C) erase_candidate(ri);
                    active.insert(ci);
                    cnt[ci] = 1;
                    if (li >= 0) add_candidate(li);
                    if (ri < C) add_candidate(ri);
                    add_candidate(ci);
                } else if (cnt[ci] == 1) {
                    erase_candidate(ci);
                    cnt[ci] = 2;
                } else {
                    ++cnt[ci];
                }
            }
            int next_r = (gi + 1 < G ? gr[gi + 1] : N + 1);
            int bottom = min(N, next_r - 1);
            long long height = (long long)bottom - top + 1;
            if (height <= 0) continue;
            int maxw = wid.empty() ? 0 : *wid.rbegin();
            if (maxw > 0) ans = max(ans, height * maxw);
        }
    }
    fout << ans << "\n";
    return 0;
}
