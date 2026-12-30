// All two-peak candidates of bounded quadratic leading coefficient.
// Each stream row is rechecked and finished by exits.py.
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
#ifdef NDEBUG
#error "Enable assertions"
#endif
using L = long long;
using Big = __int128;

L root(Big D, L hi) {
    L lo = 0;
    assert(D > 0 && Big(hi)*hi > D);
    while (hi-lo > 1) {
        L a = (lo+hi)/2;
        if (Big(a)*a <= D) lo = a;
        else hi = a;
    }
    return lo;
}

// D is positive and nonsquare.
bool pos(L a, L c, L D) {
    if (c < 0) return !pos(-a, -c, D);
    if (a >= 0) return a || c;
    return Big(c)*c*D > Big(a)*a;
}

// (p+e sqrt(D))/d. Scale by d once so that (D-p*p)/d is integral.
bool ternary(L p, L e, L d, Big D, L f) {
    p *= d;
    d *= d;
    for (int i = 0; i < 64; ++i) {
        assert(std::abs(p) < 3000000000000000000LL);
        assert(0 < d && d < 3000000000000000000LL);
        L a = p+e*f-(e<0);
        if (a < 0 || a >= d) return false;
        Big delta = D-Big(p)*p;
        assert(delta % d == 0);
        Big b = delta/d;
        if (b < 0) {
            b = -b;
            e = -e;
        } else p = -p;
        assert(b > 0 && b < 4000000000000000000LL);
        d = L(b);
        L digit = (p+e*f-(e<0))/d;
        if (digit < 1 || digit > 3) return false;
        Big next = Big(p)-digit*b;
        assert(next > -3000000000000000000LL && next < 3000000000000000000LL);
        p = L(next);
    }
    return true;
}

struct Middle { L q, r; std::string w; };
const std::vector<Middle>& words(L s, int sign) {
    static std::map<L,std::vector<Middle>> all;
    L key = sign*s;
    auto it = all.find(key);
    if (it != all.end()) return it->second;
    auto& out = all[key];
    if (s == 1) {
        if (sign < 0) out.push_back({1,1,"1"});
        else out.push_back({0,0,""});
        return out;
    }
    for (L q = 1; q < s; ++q) {
        L a = s, b = q;
        std::string w;
        while (b && a/b <= 4) {
            w += char('0'+a/b);
            L c = a%b;
            a = b;
            b = c;
        }
        if (a != 1 || b) continue;
        if ((w.size()%2 ? -1 : 1) != sign) {
            assert(w.back() >= '2');
            --w.back();
            w += '1';
        }
        if (w.find('4') != std::string::npos) continue;
        L i = 1, j = 0, r = 0, t = 1;
        for (char ch : w) {
            L d = ch-'0';
            assert(1 <= d && d <= 3);
            i += d*j; std::swap(i,j);
            r += d*t; std::swap(r,t);
        }
        assert(j == q && t == s && i*s-q*r == sign);
        if (q <= r) out.push_back({q,r,w});
    }
    return out;
}

struct Stats {
    L bases = 0, polys = 0, roots = 0, middles = 0, first = 0, pairs = 0;
};
void run(L N, int sg) {
    Stats z;
    for (L l = 1; l <= N; ++l) {
        for (L n = -std::min(l-1, N/l); n <= N/l; ++n) {
            if (!n || n == l || (sg < 0 && n < 0)) continue;
            L a = l*std::abs(n);
            for (L h = 1; h <= N/a; ++h) {
                const L H = h*std::abs(l*l-n*n);
                auto test = [&](L s) {
                    L ss = s*s;
                    if (ss%h) return;
                    ++z.bases;
                    L L0 = 3*s*l-l/(3*s)-1;
                    L L1 = 5*s*l+std::abs(n)/(3*s)+1;
                    L step = s/std::gcd(s, h*(n+sg*l));
                    for (L t = ((L0+step-1)/step)*step; t <= L1; t += step) {
                        L c = (l-sg*n)*(l-sg*n)+sg*t*t;
                        if (c%(ss/h)) continue;
                        if (std::gcd(t,std::gcd(l,n)) != 1) continue;
                        if (std::gcd(ss,std::gcd(t*(n+sg*l)*s,c)) != ss/h) continue;
                        ++z.polys;
                        L D = t*t-4*l*n;
                        if (D <= 0) continue;
                        L u = root(D, 1000000000);
                        if (u*u == D) continue;
                        for (L e : {1,-1}) {
                            if (!pos(t-6*l*s,e,D) || pos(t-10*l*s,e,D)) continue;
                            L m = (n+sg*l)*t, v = (n-sg*l)*e, r = 2*l*n*s;
                            if (n < 0) { m = -m; v = -v; r = -r; }
                            if (!pos(10*m-41*r,10*v,D) || pos(25*m-108*r,25*v,D)) continue;
                            ++z.roots;
                            L d = 2*l*s;
                            Big B = Big(d)*d*D;
                            L f = root(B, 300000000000000000LL);
                            for (auto& mid : words(s,sg)) {
                                ++z.middles;
                                if (!ternary(t-2*l*(3*s+mid.q),e,d,B,f)) continue;
                                ++z.first;
                                if (!ternary(t-2*l*(3*s+mid.r),e,d,B,f)) continue;
                                ++z.pairs;
                                std::cout << h*a << ' ' << l << ' ' << n << ' '
                                          << s << ' ' << t << ' ' << e << ' '
                                          << (mid.w.empty() ? "." : mid.w) << '\n';
                            }
                        }
                    }
                };
                for (L d = 1; d*d <= H; ++d) if (H%d == 0) {
                    test(d);
                    if (d*d != H) test(H/d);
                }
            }
        }
    }
    std::cerr << N << ' ' << sg << ' ' << z.bases << ' ' << z.polys
              << ' ' << z.roots << ' ' << z.middles << ' '
              << z.first << ' ' << z.pairs << '\n';
}

int main(int argc, char** argv) {
    assert(argc == 2);
    L N = std::atoll(argv[1]);
    assert(1 <= N && N <= 512);
    run(N,1);
    run(N,-1);
}
