#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("CAU4.INP");
    ofstream fout("CAU4.OUT");
    int n, m;
    fin >> n >> m;
    vector<int> x(n), y(n), z(n);
    for (int i = 0; i < n; ++i) fin >> x[i] >> y[i] >> z[i];
    vector<long long> old(m + 1, 0), nw(m + 1, 0);
    vector<unsigned char> choice((size_t)n * (m + 1), 0);
    vector<int> dqT(m + 1);
    vector<long long> dqV(m + 1);
    for (int idx = n - 1; idx >= 0; --idx) {
        int w = x[idx], v = y[idx], lim = z[idx];
        int maxr = min(w, m + 1);
        for (int r = 0; r < maxr; ++r) {
            int head = 0, tail = 0;
            int T = (m - r) / w;
            for (int t = 0; t <= T; ++t) {
                int c = r + t * w;
                long long val = old[c] - 1LL * t * v;
                while (head < tail && dqV[tail - 1] < val) --tail;
                dqT[tail] = t;
                dqV[tail] = val;
                ++tail;
                if (dqT[head] < t - lim) ++head;
                nw[c] = 1LL * t * v + dqV[head];
                choice[(size_t)idx * (m + 1) + c] = (unsigned char)(t - dqT[head]);
            }
        }
        old.swap(nw);
    }
    fout << old[m] << "\n";
    int cap = m;
    for (int i = 0; i < n; ++i) {
        int k = choice[(size_t)i * (m + 1) + cap];
        fout << k << "\n";
        cap -= k * x[i];
    }
    return 0;
}
