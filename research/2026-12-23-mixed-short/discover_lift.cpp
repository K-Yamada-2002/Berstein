// Floating-point discovery only. A fixed result must pass ../verify.py.
// The input layout and recipes are supplied by generate.py.
#ifdef NDEBUG
#error "Build the search with assertions enabled"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
const int MAX = 200;
struct State {
    int tr[3];
    double r[2], m, M;
    string word;
    int partial, second = -1, third=-1;
} s[MAX];
int n, W, D, depth, tick;
constexpr int drop = 1, period = 8;
bool extreme;
double lp, U;
struct Span {
    int l, h;
    bool operator==(Span b) const { return l == b.l && h == b.h; }
};
using Set = vector<Span>;
struct Continuous {
    double l, h;
};
vector<Set> table;
vector<int> lastchange;
struct Axis {
    int to, len, son, end, prev;
    double l, h, w, scale;
    double left = 0, right = 0, level = 0;
    bool restrictable() const { return s[to].partial >= 0; }
    Axis restricted() const {
        return {s[to].partial, len, 0, 0, prev, left, right, right - left, level};
    }
    double left2 = 0, right2 = 0, level2 = 0;
    double left3=0, right3=0, level3=0;
    bool extra() const { return s[to].third >= 0; }
    Axis supplementary() const {
        return {s[to].third, len, 0, 0, prev, left3,right3,right3-left3,level3};
    }
    bool other() const { return s[to].second >= 0; }
    Axis alternative() const {
        return {s[to].second, len, 0, 0, prev, left2, right2, right2 - left2, level2};
    }
};
using Mat = array<int, 4>;
// Full axis tree for one state and one choice of shape.
struct Data {
    vector<Axis> a;
    int fill(int src, int i, int prev, int len, Mat f, double r) {
        const auto &u = s[src];
        auto [p, q, c, d] = f;
        auto norm = [&](double z) {
            double t = (p * z + q) / (c * z + d);
            return (t - u.m) * (1 + r * u.M) / (u.M - u.m) / (1 + r * t);
        };
        double l = norm(s[i].m), h = norm(s[i].M);
        if (l > h)
            swap(l, h);
        if (len == 0)
            l = 0, h = 1;
        int root = a.size();
        a.push_back({i, len, 0, 0, prev, l, h, h - l, log(h - l) / lp});
        if (a.back().restrictable()) {
            auto &z = a.back();
            const auto &alt = s[s[i].partial];
            z.left = norm(alt.m);
            z.right = norm(alt.M);
            if (z.left > z.right)
                swap(z.left, z.right);
            z.level = log(z.right - z.left) / lp;
        }
        if (a.back().other()) {
            auto &z = a.back();
            const auto &alt = s[s[i].second];
            z.left2 = norm(alt.m);
            z.right2 = norm(alt.M);
            if (z.left2 > z.right2)
                swap(z.left2, z.right2);
            z.level2 = log(z.right2 - z.left2) / lp;
        }
        if (a.back().extra()) {
            auto &z=a.back();
            const auto& alt=s[s[i].third];
            z.left3=norm(alt.m);z.right3=norm(alt.M);
            if(z.left3>z.right3)swap(z.left3,z.right3);
            z.level3=log(z.right3-z.left3)/lp;
        }
        return root;
    }
    void init(int i, double r) {
        vector<Mat> f{{1, 0, 0, 1}};
        fill(i, i, -1, 0, f[0], r);
        for (int j = 0; j < int(a.size()); j++) {
            auto [p, q, c, d] = f[j];
            a[j].son = a.size();
            if (a[j].len < depth)
                for (int e = 1; e <= 3; e++) {
                    int t = s[a[j].to].tr[e - 1];
                    if (t < 0)
                        continue;
                    f.push_back({q, p + e * q, d, c + e * d});
                    fill(i, t, j, a[j].len + 1, f.back(), r);
                }
            a[j].end = a.size();
        }
    }
};
vector<Data> axes[MAX];
// Phase one. Delete height atoms missed by one sample of each parameter.
struct Box {
    int i, j, k, sg;
    const vector<Axis> &A, &B;
    double q, p;
    vector<Continuous> missing;
    int visits = 0;
    // remove [x,y] from list of uncovered portions.
    bool useful(double x, double y) {
        for (auto [l, h] : missing) {
            if (l > y - 1e-11)
                return false;
            if (h > x + 1e-11)
                return true;
        }
        return false;
    }
    void cover(double x, double y) {
        constexpr double tol = 1e-11;
        for (int a = 0; a < int(missing.size()); a++) {
            Continuous &z = missing[a];
            if (z.l >= y - tol)
                break;
            if (z.h <= x + tol)
                continue;
            if (z.l < x - tol && z.h > y + tol) {
                double h = z.h;
                z.h = x;
                missing.insert(missing.begin() + a + 1, {y, h});
                break;
            } else if (z.l < x - tol)
                z.h = x;
            else if (z.h > y + tol) {
                z.l = y;
                break;
            } else {
                missing.erase(missing.begin() + a);
                a--;
            }
        }
    }
    double kk;
    void visit(int u, int v) {
        if (missing.empty())
            return;
        const auto &a = A[u];
        const auto &b = B[v];
        double l = p * a.l + q * (sg ? 1 - b.h : b.l), w = p * a.w + q * b.w;
        if (!useful(l, l + w))
            return;
        visits++;
        double ratio = kk + b.scale - a.scale;
        auto donate = [&](const Axis &a, const Axis &b) {
            double l = p * a.l + q * (sg ? 1 - b.h : b.l), w = p * a.w + q * b.w;
            if (!useful(l, l + w))
                return;
            double ratio = kk + b.scale - a.scale;
            int r = int(floor(ratio));
            if (-W <= r && r < W) {
                int t = sg ^ ((a.len + b.len) & 1);
                int idx = (r >= 0 ? 2 * (b.to * n + a.to) + t : 2 * (a.to * n + b.to) + t) * W + W +
                          (r >= 0 ? -1 - r : r);
                const auto &z = table[idx];
                if (((a.len & 1) ^ (r >= 0 && t)) != 0) {
                    for (auto [x, y] : z)
                        cover(l + w * (D - y) / D, l + w * (D - x) / D);
                } else {
                    for (auto [x, y] : z)
                        cover(l + w * x / D, l + w * y / D);
                }
            }
        };
        if (u || v)
            donate(a,b);
        if (a.restrictable())
            donate(a.restricted(),b);
        if (b.restrictable())
            donate(a,b.restricted());
        if (a.restrictable() && b.restrictable())
            donate(a.restricted(),b.restricted());
        if (a.other())
            donate(a.alternative(),b);
        if (b.other())
            donate(a,b.alternative());
        if (a.other() && b.restrictable())
            donate(a.alternative(),b.restricted());
        if (a.restrictable() && b.other())
            donate(a.restricted(),b.alternative());
        if (a.other() && b.other())
            donate(a.alternative(),b.alternative());
        if(a.extra())donate(a.supplementary(),b);
        if(b.extra())donate(a,b.supplementary());
        if(a.extra()&&b.extra())donate(a.supplementary(),b.supplementary());
        if(a.extra()&&b.restrictable())donate(a.supplementary(),b.restricted());
        if(b.extra()&&a.restrictable())donate(a.restricted(),b.supplementary());
        if(a.extra()&&b.other())donate(a.supplementary(),b.alternative());
        if(b.extra()&&a.other())donate(a.alternative(),b.supplementary());
        if (missing.empty() || !useful(l, l + w))
            return;
        if (a.len + b.len >= depth)
            return;
        bool x = !v || a.scale < kk + B[b.prev].scale;
        bool y = !u || kk + b.scale <= A[a.prev].scale;
        if (x && ratio < W) {
            for (int z = a.son; z < a.end; z++)
                visit(z, v);
        }
        if (y && ratio >= -W && !missing.empty()) {
            for (int z = b.son; z < b.end; z++)
                visit(u, z);
        }
    }
    Set check(const Set &old) {
        for (auto [l, h] : old)
            missing.push_back({l / double(D), h / double(D)});
        visit(0, 0);
        if (missing.empty())
            return old;
        Set out;
        int j = 0;
        for (auto [l, h] : old) {
            int cur = l;
            for (; j < int(missing.size()) && missing[j].l < h / double(D); j++) {
                int lo = floor(missing[j].l * D + 1e-8), hi = ceil(missing[j].h * D - 1e-8);
                if (lo - cur >= drop)
                    out.push_back({cur, lo});
                cur = max(cur, hi);
            }
            if (h - cur >= drop)
                out.push_back({cur, h});
        }
        return out;
    }
};
void sample(int rounds, int fixed_states) {
    double c = clock();
    int steady = 0;
    for (int it = 0; it < rounds; it++) {
        long long size = 0, calls = 0, chg = 0, len = 0;
        int mx = 0;
        int aa = 0, bb = 0;
        double off = .5;
        {
            int pos = it % period;
            aa = pos & 1;
            bb = (pos >> 1) & 1;
            off = ((pos / 4) + 0.5) * 4 / period;
            if (extreme)
                off = pos < 4 ? .00001 : .99999;
            if ((it / period) % 2)
                off = 1 - off;
        }
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                for (int sg = 0; sg < 2; sg++) {
                    if (i < fixed_states && j < fixed_states)
                        continue;
                    auto &a = axes[i][aa].a;
                    auto &b = axes[j][bb].a;
                    Box z{i, j, 0, sg, a, b, 0, 0, {}, 0, 0};
                    for (int k = -W; k < 0; k++) {
                        int id = (2 * (i * n + j) + sg) * W + k + W;
                        auto &v = table[id];
                        if (v.empty())
                            continue;
                        double r = exp(lp * (k + off));
                        z.kk = k + off;
                        z.q = r / (1 + r);
                        z.p = 1 - z.q;
                        z.k = k;
                        z.missing.clear();
                        Set w = z.check(v);
                        chg += v != w;
                        v = std::move(w);
                        size += v.size();
                        mx = max(mx, int(v.size()));
                        for (auto [l, h] : v)
                            len += h - l;
                    }
                    calls += z.visits;
                }
        double score = len / double(D) / table.size();
        cout << it + 1 << " " << score << " " << size << " " << mx << " " << chg << " " << calls
             << " " << (clock() - c) / CLOCKS_PER_SEC << endl;
        if (!chg)
            steady++;
        else
            steady = 0;
        if (steady >= period)
            break;
    }
}
// Phase two. Intersect the usable runs across descendant ratio bins.
struct Node {
    int edge[2], bottom[2], k[2];
};
int S, T, limit;
int slots = 1, stride;
vector<int> owner;
struct Loss {
    double l, h;
    int first, end;
};
using Partition = vector<pair<int, Set>>;
vector<double> weights;
// Cached dependencies are a search optimization only. The low 20 bits
// encode two height knots. The remaining bits encode a child row.
struct Ledger {
    vector<uint64_t> children;
    int epoch = 0;
    bool done = false;
    bool valid() {
        if (!done)
            return false;
        for (uint64_t dep : children) {
            int i = dep >> 20;
            if (lastchange[i] <= epoch)
                continue;
            int l = (dep >> 10) & 1023, h = dep & 1023;
            bool found = false;
            for (auto [a, b] : table[i]) {
                if (a > l)
                    break;
                if (b >= h) {
                    found = true;
                    break;
                }
            }
            if (!found)
                return false;
        }
        return true;
    }
};
vector<Ledger> ledger;
long long calls = 0, visits = 0, runs = 0, miss = 0, holes = 0, deps = 0, capped = 0;
// One removal sweep for one cell. Later rows see earlier deletions.
struct Test {
    int i, j, k, sg, cell;
    vector<vector<Continuous>> todo;
    Ledger &cache;
    vector<Loss> gaps;

    int seen = 0;
    Test(int i, int j, int k, int sg, int cell)
        : i(i), j(j), k(k), sg(sg), cell(cell), todo(40), cache(ledger[cell]) {}
    struct Part {
        Test *t;
        Node box;
        vector<Continuous> &want;
        const vector<Axis> *a[2], *b[2];
        double k0, k1, mix[2];
        int g;
        Part(Test *parent, Node n, int lvl) : t(parent), box(n), want(t->todo[lvl]), g(t->sg) {
            k0 = t->k + n.k[0] / double(T);
            k1 = t->k + n.k[1] / double(T);
            for (int h : {0, 1}) {
                a[h] = &axes[t->i][n.edge[h]].a;
                b[h] = &axes[t->j][n.bottom[h ^ g]].a;
                mix[h] = weights[(W + t->k) * T + n.k[h]];
            }
        }
        bool useful(double x, double y) const {
            for (auto [l, h] : want) {
                if (l >= y - 1e-11)
                    return false;
                if (h > x + 1e-11)
                    return true;
            }
            return false;
        }
        bool apply(double x, double y) {
            if (y <= x)
                return false;
            constexpr double tol = 1e-11;
            bool used = false;
            for (int a = 0; a < int(want.size()); a++) {
                Continuous &z = want[a];
                if (z.l >= y - tol)
                    break;
                if (z.h <= x + tol)
                    continue;
                used = true;
                if (z.l < x - tol && z.h > y + tol) {
                    double h = z.h;
                    z.h = x;
                    want.insert(want.begin() + a + 1, {y, h});
                    break;
                } else if (z.l < x - tol)
                    z.h = x;
                else if (z.h > y + tol) {
                    z.l = y;
                    break;
                } else {
                    want.erase(want.begin() + a);
                    a--;
                }
            }
            return used;
        }
        double project(double x, double y, int high) const {
            return x + mix[high ^ (y < x)] * (y - x);
        }
        // Common bands in every intersected row
        bool tryRange(int r, int s, int x, int y, int sign, int flip, double p0, double p1,
                      double q0, double q1, double a0, double a1, double b0, double b1) {
            // Merge adjacent slots when they reference the same row in
            // the same orientation. Restricting this list only skips moves.
            int id[64], size = 0;
            bool backwards[64];
            for (int k = r; k <= s; k++) {
                int ab = k < 0 ? x * n + y : y * n + x;
                int j = (2 * ab + sign + 1) * W * slots + (k < 0 ? k : -1 - k);
                if (slots > 1)
                    j = owner[j];
                bool rev = flip ^ (k >= 0 && sign);
                if (size && id[size - 1] == j && backwards[size - 1] == rev)
                    continue;
                if (size == 64)
                    return false;
                id[size] = j;
                backwards[size++] = rev;
            }
            r = 0;
            s = size - 1;
            auto patch = [&](int l, int h) {
                double z = project(p1 + a1 * (l / double(D)), q1 + b1 * (l / double(D)), 1);
                double w = project(p0 + a0 * (h / double(D)), q0 + b0 * (h / double(D)), 0);
                if (!apply(z, w))
                    return false;
                for (int k = r; k <= s; k++) {
                    bool rev = backwards[k];
                    int a = rev ? D - h : l, b = rev ? D - l : h;
                    uint64_t dep = (uint64_t(id[k]) << 20) | (a << 10) | b;
                    t->cache.children.push_back(dep);
                }
                return true;
            };
            bool used = false;
            auto &v = table[id[r]];
            if (v.empty())
                return false;
            if (r == s) {
                if (backwards[r]) {
                    for (auto [l, h] : v)
                        used |= patch(D - h, D - l);
                } else {
                    for (auto [l, h] : v)
                        used |= patch(l, h);
                }
            } else {
                int ptr[64];
                if (s - r >= 64)
                    return false;
                fill_n(ptr, s - r + 1, 0);
                int l = 0, h = D;
                while (true) {
                    int end = D;
                    for (int k = r; k <= s; k++) {
                        const auto &z = table[id[k]];
                        int &hidx = ptr[k - r];
                        bool rev = backwards[k];
                        while (hidx < int(z.size())) {
                            Span b = rev ? z[z.size() - 1 - hidx] : z[hidx];
                            int high = rev ? D - b.l : b.h;
                            if (high > l) {
                                end = min(end, high);
                                l = max(l, rev ? D - b.h : b.l);
                                h = min(h, high);
                                break;
                            }
                            hidx++;
                        }
                        if (hidx >= int(z.size()))
                            return used;
                    }
                    if (h > l)
                        used |= patch(l, h);
                    if (end >= D || want.empty())
                        return used;
                    l = max(end, l);
                    h = D;
                }
            }
            return used;
        }
        void visit(int u, int v) {
            if (want.empty())
                return;
            auto &x = (*a[0])[u];
            auto &y = (*b[0])[v];
            auto &X = (*a[1])[u];
            auto &Y = (*b[1])[v];
            double p0 = x.l, p1 = X.l, q0 = g ? 1 - y.h : y.l, q1 = g ? 1 - Y.h : Y.l;
            double low = project(p1, q1, 1), high = project(x.h, g ? 1 - y.l : y.h, 0);
            if (!useful(low, high))
                return; // may miss descendants near an end
            visits++;
            int lo = int(floor(slots * (k0 + min(y.scale, Y.scale) - max(x.scale, X.scale)) + 1e-9));
            int hi = int(ceil(slots * (k1 + max(y.scale, Y.scale) - min(x.scale, X.scale)) - 1e-9)) - 1;
            auto donate = [&](const Axis &x, const Axis &X, const Axis &y, const Axis &Y) {
                double p0 = x.l, p1 = X.l, q0 = g ? 1 - y.h : y.l, q1 = g ? 1 - Y.h : Y.l;
                if (!useful(project(p1,q1,1), project(x.h,g ? 1-y.l : y.h,0)))
                    return;
                int lo = int(floor(slots*(k0 + min(y.scale,Y.scale) - max(x.scale,X.scale)) + 1e-9));
                int hi = int(ceil(slots*(k1 + max(y.scale,Y.scale) - min(x.scale,X.scale)) - 1e-9))-1;
                int sign = g ^ ((x.len + y.len) & 1);
                if (lo >= -W*slots && hi < W*slots && lo <= hi &&
                    tryRange(lo,hi,x.to,y.to,sign,x.len & 1,p0,p1,q0,q1,x.w,X.w,y.w,Y.w))
                    runs++;
            };
            if (u || v)
                donate(x,X,y,Y);
            if (x.restrictable())
                donate(x.restricted(),X.restricted(),y,Y);
            if (y.restrictable())
                donate(x,X,y.restricted(),Y.restricted());
            if (x.restrictable() && y.restrictable())
                donate(x.restricted(),X.restricted(),y.restricted(),Y.restricted());
            if (x.other())
                donate(x.alternative(),X.alternative(),y,Y);
            if (y.other())
                donate(x,X,y.alternative(),Y.alternative());
            if (x.other() && y.restrictable())
                donate(x.alternative(),X.alternative(),y.restricted(),Y.restricted());
            if (x.restrictable() && y.other())
                donate(x.restricted(),X.restricted(),y.alternative(),Y.alternative());
            if (x.other() && y.other())
                donate(x.alternative(),X.alternative(),y.alternative(),Y.alternative());
            if(x.extra())donate(x.supplementary(),X.supplementary(),y,Y);
            if(y.extra())donate(x,X,y.supplementary(),Y.supplementary());
            if(x.extra()&&y.extra())donate(x.supplementary(),X.supplementary(),y.supplementary(),Y.supplementary());
            if(x.extra()&&y.restrictable())donate(x.supplementary(),X.supplementary(),y.restricted(),Y.restricted());
            if(y.extra()&&x.restrictable())donate(x.restricted(),X.restricted(),y.supplementary(),Y.supplementary());
            if(x.extra()&&y.other())donate(x.supplementary(),X.supplementary(),y.alternative(),Y.alternative());
            if(y.extra()&&x.other())donate(x.alternative(),X.alternative(),y.supplementary(),Y.supplementary());
            if (!useful(low, high))
                return;
            if (x.len + y.len >= depth)
                return;
            bool left = !v || x.scale < k0 + (*b[0])[y.prev].scale;
            bool right = !u || k0 + y.scale <= (*a[0])[x.prev].scale;
            if (left && hi < W * slots) {
                for (int z = x.son; z < x.end; z++)
                    visit(z, v);
            }
            if (!want.empty() && right && lo >= -W * slots) {
                for (int z = y.son; z < y.end; z++)
                    visit(u, z);
            }
        }
        bool divide(Node &x, Node &y) {
            x = y = box;
            double h = mix[0];
            double dx = box.edge[1] - box.edge[0], dy = box.bottom[1] - box.bottom[0],
                   dk = box.k[1] - box.k[0];
            if (dx == 1 && dy == 1 && dk == 1)
                return false;
            dx = dx > 1 ? dx / S * (s[t->i].r[1] - s[t->i].r[0]) * (1 - h) * .12 : 0;
            dy = dy > 1 ? dy / S * (s[t->j].r[1] - s[t->j].r[0]) * h * .12 : 0;
            dk = dk > 1 ? dk / T * lp * h * (1 - h) * .65 : 0;
            auto split = [](int *x, int *y) { x[1] = y[0] = (x[0] + x[1]) / 2; };
            if (dk >= max(dx, dy))
                split(x.k, y.k);
            else if (dx >= dy)
                split(x.edge, y.edge);
            else
                split(x.bottom, y.bottom);
            return true;
        }
    };
    // A failure at the subdivision cap costs a whole atom, regardless
    // of whether the uncovered part is a real projection gap.
    void rec(Node box, int lev) {
        calls++;
        seen++;
        Part p(this, box, lev);
        p.visit(0, 0);
        if (p.want.empty())
            return;
        Node x, y;
        if (seen < limit && p.divide(x, y)) {
            todo[lev + 1] = p.want;
            rec(x, lev + 1);
            todo[lev + 1] = p.want;
            if (!gaps.empty()) {
                Part z(this, y, lev + 1);
                for (auto [l, h, first, end] : gaps)
                    if (first * stride <= y.k[0] && y.k[1] <= end * stride)
                        z.apply(l, h);
                if (z.want.empty())
                    return;
            }
            rec(y, lev + 1);
        } else {
            miss++;
            capped += seen >= limit;
            for (auto [l, h] : p.want) {
                holes++;
                double low = floor(l * D + 1e-9) / D, high = ceil(h * D - 1e-9) / D;
                gaps.push_back({low, high, box.k[0] / stride, (box.k[1] + stride - 1) / stride});
            }
        }
    }
    bool propose(int start, int last, Partition &out) {
        cache.children.clear();
        cache.done = true;
        cache.epoch = tick;
        auto &z = table[cell];
        for (auto [l, h] : z)
            todo[0].push_back({l / double(D), h / double(D)});
        rec({{0, S}, {0, S}, {start * stride, last * stride}}, 0);
        auto &c = cache.children;
        sort(c.begin(), c.end());
        c.erase(unique(c.begin(), c.end()), c.end());
        deps += c.size();
        if (gaps.empty())
            return false;

        // Retain the other slots when an atom is lost in just one slot.
        for (int f = start; f < last; f++) {
            todo[0].clear();
            for (auto [l, h] : z)
                todo[0].push_back({l / double(D), h / double(D)});
            Part p(this, {{0, S}, {0, S}, {0, T}}, 0);
            for (auto [l, h, first, end] : gaps)
                if (first <= f && f < end)
                    p.apply(l, h);
            Set v;
            for (auto [l, h] : todo[0]) {
                int a = round(l * D), b = round(h * D);
                if (b - a >= drop)
                    v.push_back({a, b});
            }
            if (!out.empty() && out.back().second == v)
                out.back().first = f + 1;
            else
                out.emplace_back(f + 1, std::move(v));
        }
        return out.size() > 1 || out[0].second != z;
    }

    bool check() {
        Partition out;
        if (!propose(0, 1, out))
            return false;
        table[cell] = std::move(out[0].second);
        lastchange[cell] = ++tick;
        return true;
    }
};

// Split only where losses differ within a bin. A split retires the
// original row, invalidating any cached reference to its old runs.
int next_slot(int base, int start) {
    int k = start + 1;
    while (k < slots && owner[base + k] == owner[base + start])
        k++;
    return k;
}
int refine(const char *initial, const char *result, int rounds) {
    int rows = 2 * n * n * W;
    owner.resize(rows * slots);
    ifstream in(initial);
    for (int i = 0; i < rows; i++) {
        string line;
        assert(getline(in, line));
        istringstream pairs(line);
        table[i].clear();
        while (!(pairs >> ws).eof()) {
            int l, h;
            pairs >> l >> h;
            assert(pairs && 0 <= l && l < h && h <= D);
            table[i].push_back({l, h});
        }
        fill_n(owner.begin() + i * slots, slots, i);
    }
    assert(in.peek() == EOF);
    for (int r = 1; r <= rounds; r++) {
        int changed = 0, leaves = 0;
        for (int z = 0; z < rows; z++) {
            int base = z * slots, g = z / W, k = z % W - W;
            for (int f = 0; f < slots;) {
                int id = owner[base + f], end = next_slot(base, f);
                Partition out;
                leaves++;
                if (!table[id].empty() && !ledger[id].valid() &&
                    Test(g / 2 / n, g / 2 % n, k, g % 2, id).propose(f, end, out)) {
                    changed++;
                    lastchange[id] = ++tick;
                    if (out.size() == 1)
                        table[id] = std::move(out.front().second);
                    else {
                        Set().swap(table[id]);
                        ledger[id] = Ledger{};
                        int start = f;
                        for (auto &[h, v] : out) {
                            fill_n(owner.begin() + base + start, h - start, int(table.size()));
                            table.push_back(std::move(v));
                            ledger.emplace_back();
                            lastchange.push_back(tick);
                            start = h;
                        }
                        leaves += int(out.size()) - 1;
                    }
                }
                f = end;
            }
        }
        cout << "slots " << r << " rows " << leaves << " changed " << changed << endl;
        if (changed)
            continue;
        ofstream file(result);
        for (int base = 0; base < rows * slots; base += slots) {
            for (int f = 0; f < slots;) {
                const auto &row = table[owner[base + f]];
                int end = next_slot(base, f);
                file << end << " " << row.size();
                for (auto [l, h] : row)
                    file << " " << l << " " << h;
                file << (end < slots ? " " : "\n");
                f = end;
            }
        }
        file.close();
        assert(file);
        return 0;
    }
    return 2;
}

void save_masks(const char *path) {
    ofstream out(path);
    for (const auto &row : table) {
        for (auto [a, b] : row)
            out << a << " " << b << " ";
        out << "\n";
    }
    out.close();
    assert(out);
}

int main(int argc, char **argv) {
    bool stage = argc == 17 && string(argv[14]) == "stage";
    assert(argc == 14 || argc == 16 || stage);
    ifstream in(argv[1]);
    in >> n >> U;
    assert(in && n >= 1 && n < MAX);
    for (int i = 0; i < n; i++) {
        auto &u = s[i];
        double a, b, c, d;
        in >> u.tr[0] >> u.tr[1] >> u.tr[2] >> u.r[0] >> u.r[1] >> a >> b >> c >> d >> u.word >> u.partial;
        assert(in);
        u.r[0] /= U;
        u.r[1] /= U;
        u.m = (a + b) / 2 / U;
        u.M = (c + d) / 2 / U;
    }
    if (!(in >> ws).eof()) {
        for (int i = 0; i < n; i++) {
            in >> s[i].second;
            assert(in && -1 <= s[i].second && s[i].second < n);
        }
    }
    if (!(in >> ws).eof()) {
       for(int i=0;i<n;i++) {
           in>>s[i].third; assert(in && -1<=s[i].third && s[i].third<n);
       }
    }
    assert((in >> ws).eof());
    W = atoi(argv[2]);
    lp = atof(argv[3]) / W;
    D = atoi(argv[4]);
    depth = atoi(argv[5]);
    S = atoi(argv[6]);
    T = atoi(argv[7]);
    limit = atoi(argv[8]);
    int rounds = atoi(argv[9]), seed_depth = atoi(argv[10]), seed_steps = atoi(argv[11]);
    extreme = atoi(argv[12]) != 0;
    assert(1 <= W && W <= 600 && 1 <= D && D < 1024 && lp > 0);
    assert(1 <= S && S <= 32 && 1 <= T && T <= 192 && 1 <= limit && limit <= 8192);
    assert(1 <= seed_depth && seed_depth <= 8 && 1 <= depth && depth <= 8);
    assert((stage ? 0 : 1) <= seed_steps && seed_steps <= 80);
    assert((stage ? 0 : 1) <= rounds && rounds <= 100 && seed_steps + rounds > 0);
    slots = argc == 16 ? atoi(argv[14]) : 1;
    assert(1 <= slots && slots <= 32 && T % slots == 0);
    stride = T / slots;
    int final_depth = depth;
    depth = seed_depth;
    table.resize(2 * n * n * W, Set{{0, D}});
    if (const char* e = getenv("PAIR_SPLIT")) {
        int off=atoi(e);
        assert(0<off && off<n);
        for(int i=0;i<n;i++) for(int j=0;j<n;j++) if((i<off)==(j<off))
          for(int k=0;k<2*W;k++) table[(i*n+j)*2*W+k].clear();
    }
    int prior = stage ? atoi(argv[15]) : 0;
    if (prior) {
        assert(1 <= prior && prior <= n);
        ifstream f(argv[16]);
        string line;
        for (int i = 0; i < prior; i++)
            for (int j = 0; j < prior; j++)
                for (int k = 0; k < 2*W; k++) {
                    assert(getline(f, line));
                    istringstream data(line);
                    auto &row = table[2*W*(i*n+j)+k];
                    row.clear();
                    int a,b;
                    while (data >> a >> b) {
                        assert(0 <= a && a < b && b <= D);
                        row.push_back({a,b});
                    }
                }
        assert(f.peek() == EOF);
    }
    if (slots == 1 && seed_steps) {
        for (int i = 0; i < n; i++) {
            axes[i].resize(2);
            for (int j = 0; j < 2; j++)
                axes[i][j].init(i, s[i].r[j]);
        }
        cout << "samples: pass fraction runs max_runs changed visits CPU_seconds" << endl;
        sample(seed_steps, prior);
        if (rounds == 0) {
            save_masks(argv[13]);
            return 0;
        }
        for (int i = 0; i < n; i++)
            axes[i].clear();
    }
    depth = final_depth;
    for (int i = 0; i < n; i++) {
        axes[i].resize(S + 1);
        for (int j = 0; j <= S; j++)
            axes[i][j].init(i, s[i].r[0] + (s[i].r[1] - s[i].r[0]) * j / S);
    }
    for (int d = -W * T; d <= 0; d++) {
        double q = exp(lp * d / T);
        weights.push_back(q / (1 + q));
    }
    cout << "boxes: pass fraction runs changed boxes visits accepted failed holes dependencies "
            "capped CPU_seconds"
         << endl;
    ledger.resize(table.size());
    lastchange.resize(table.size());
    if (slots > 1)
        return refine(argv[15], argv[13], rounds);
    auto start = clock();
    for (int r = 1; r <= rounds; r++) {
        calls = visits = runs = miss = holes = deps = capped = 0;
        long long len = 0, count = 0;
        int chg = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                for (int sg = 0; sg < 2; sg++)
                    for (int k = -W; k < 0; k++) {
                        int id = (2 * (i * n + j) + sg) * W + W + k;
                        auto &v = table[id];
                        if (v.empty())
                            continue;
                        if (!ledger[id].valid())
                            chg += Test(i, j, k, sg, id).check();
                        count += v.size();
                        for (auto [a, b] : v)
                            len += b - a;
                    }
        double score = len / double(D) / table.size();
        cout << r << " " << score << " " << count << " " << chg << " " << calls << " " << visits
             << " " << runs << " " << miss << " " << holes << " " << deps << " " << capped << " "
             << (clock() - start) / double(CLOCKS_PER_SEC) << endl;
        if (!chg || r == rounds) {
            save_masks(argv[13]);
            return chg ? 2 : 0;
        }
    }
    return 1;
}
