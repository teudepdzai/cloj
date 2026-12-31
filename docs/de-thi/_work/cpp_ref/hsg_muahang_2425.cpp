#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll INF = (1LL << 62);

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("MUAHANG.INP");
    ofstream fout("MUAHANG.OUT");
    int N, M;
    if (!(fin >> N >> M)) return 0;
    vector<int> A(N);
    vector<ll> T(N);
    for (int i = 0; i < N; ++i) fin >> A[i];
    for (int i = 0; i < N; ++i) fin >> T[i];
    vector<vector<int>> pos(M + 1);
    for (int i = 0; i < N; ++i) pos[A[i]].push_back(i + 1);
    vector<int> prev = pos[1];
    vector<ll> dp(prev.size());
    for (size_t j = 0; j < prev.size(); ++j) dp[j] = T[prev[j] - 1];
    for (int prod = 2; prod <= M; ++prod) {
        const vector<int> &cur = pos[prod];
        int lp = (int)prev.size();
        vector<ll> pre(lp), suf(lp);
        ll best = INF;
        for (int j = 0; j < lp; ++j) {
            best = min(best, dp[j] - prev[j]);
            pre[j] = best;
        }
        best = INF;
        for (int j = lp - 1; j >= 0; --j) {
            best = min(best, dp[j] + prev[j]);
            suf[j] = best;
        }
        int j = 0;
        vector<ll> ndp(cur.size());
        for (size_t k = 0; k < cur.size(); ++k) {
            int p = cur[k];
            while (j < lp && prev[j] < p) ++j;
            best = INF;
            if (j < lp) best = min(best, suf[j] - p);
            if (j > 0) best = min(best, pre[j - 1] + p);
            ndp[k] = best + T[p - 1];
        }
        prev = cur;
        dp.swap(ndp);
    }
    ll ans = *min_element(dp.begin(), dp.end());
    fout << ans << "\n";
    return 0;
}
