#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("TROCHOI.INP");
    ofstream fout("TROCHOI.OUT");
    int N, Q;
    if (!(fin >> N >> Q)) return 0;
    struct Query { long long P; int X, Y; };
    vector<Query> queries(Q);
    unordered_map<long long, int> id;
    id.reserve(Q * 2 + 10);
    vector<long long> uniq;
    for (int i = 0; i < Q; ++i) {
        fin >> queries[i].P >> queries[i].X >> queries[i].Y;
        if (!id.count(queries[i].P)) {
            int idx = (int)uniq.size();
            id[queries[i].P] = idx;
            uniq.push_back(queries[i].P);
        }
    }
    int K = (int)uniq.size();
    vector<int> rows(K), cols(K);
    for (int i = 0; i < K; ++i) {
        long long z = uniq[i] - 1;
        rows[i] = (int)(z / N) + 1;
        cols[i] = (int)(z % N) + 1;
    }
    for (int qi = 0; qi < Q; ++qi) {
        long long P = queries[qi].P;
        int X = queries[qi].X, Y = queries[qi].Y;
        int idx = id[P];
        int r = rows[idx], c = cols[idx];
        int s = (Y - c + N) % N;
        int ans = min(s, N - s);
        if (s) {
            for (int i = 0; i < K; ++i) {
                if (rows[i] == r) {
                    cols[i] = (cols[i] - 1 + s) % N + 1;
                }
            }
        }
        int t = (X - r + N) % N;
        ans += min(t, N - t);
        if (t) {
            for (int i = 0; i < K; ++i) {
                if (cols[i] == Y) {
                    rows[i] = (rows[i] - 1 + t) % N + 1;
                }
            }
        }
        fout << ans << "\n";
    }
    return 0;
}
