#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("DELROW.INP");
    ofstream fout("DELROW.OUT");
    int n, m;
    if (!(fin >> n >> m)) return 0;
    vector<string> rows(n);
    for (int i = 0; i < n; ++i) fin >> rows[i];
    vector<int> rank(m, 0), nxt(m, 0);
    int size = (m + 1) * 26;
    vector<int> seen(size, -1), ids(size, 0);
    for (int r = n - 1; r >= 0; --r) {
        int cnt = 0;
        for (int j = 0; j < m; ++j) {
            int key = rank[j] * 26 + (rows[r][j] - 'a');
            if (seen[key] != r) {
                seen[key] = r;
                ids[key] = cnt++;
            }
            nxt[j] = ids[key];
        }
        if (cnt == m) {
            fout << r << "\n";
            return 0;
        }
        rank.swap(nxt);
    }
    fout << 0 << "\n";
    return 0;
}
