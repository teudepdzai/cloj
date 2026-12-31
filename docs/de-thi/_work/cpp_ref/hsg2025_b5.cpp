#include <bits/stdc++.h>
using namespace std;
using i128 = __int128_t;

static long long isqrtll(long long x) {
    long long r = (long long)sqrt((long double)x);
    while ((__int128)(r + 1) * (r + 1) <= x) ++r;
    while ((__int128)r * r > x) --r;
    return r;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    ifstream fin("BANSUNG.INP");
    ofstream fout("BANSUNG.OUT");
    int N; long long K;
    if (!(fin >> N >> K)) return 0;
    vector<long long> A(N);
    for (int i = 0; i < N; ++i) fin >> A[i];
    long long hi = 0;
    for (long long j = 1; j <= N; ++j) {
        hi = max(hi, A[j - 1] + (j - 1) * (j - 1));
    }
    auto can = [&](long long X) -> bool {
        if (K == 1) {
            // one shot at target 1 must destroy all
            for (long long j = 1; j <= N; ++j) {
                if ((__int128)X - (__int128)(j - 1) * (j - 1) < A[j - 1]) return false;
            }
            return true;
        }
        long long R = isqrtll(X - 1);
        vector<long long> ts(N + 2, 0);
        i128 sumA = 0, sumB = 0, sumC = 0;
        long long total = 0;
        for (long long j = 1; j <= N; ++j) {
            long long rem = j - R - 1;
            if (rem >= 1 && ts[rem]) {
                long long tr = ts[rem];
                sumC -= tr;
                sumB -= (i128)2 * tr * rem;
                sumA -= (i128)tr * (X - (i128)rem * rem);
            }
            i128 D = sumA + sumB * j - sumC * (i128)j * j;
            long long aj = A[j - 1];
            if (D < aj) {
                i128 diff = (i128)aj - D;
                long long tj = (long long)((diff + X - 1) / X);
                total += tj;
                if (total > K) return false;
                ts[j] = tj;
                sumC += tj;
                sumB += (i128)2 * tj * j;
                sumA += (i128)tj * ((i128)X - (i128)j * j);
            }
        }
        return total <= K;
    };
    long long lo = 1;
    while (lo < hi) {
        long long mid = lo + (hi - lo) / 2;
        if (can(mid)) hi = mid; else lo = mid + 1;
    }
    fout << lo << "\n";
    return 0;
}
