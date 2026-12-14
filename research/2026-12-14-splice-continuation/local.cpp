// Every advance supplies three actual words sharing a central block.
// Only the comparisons in visit() authorize an advance.
#include <algorithm>
#include <cstdint>
#include <deque>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Int = int64_t;
using Wide = __int128_t;
constexpr Int unit = Int(1) << 54;
int common, marginBits;
constexpr Int dcap = Int(1) << 31;

void require(bool ok) {
    if (!ok) throw runtime_error("splice check failed");
}

// Compute floor(p*2^54/q) without forming a too-wide numerator.
pair<Int,Wide> quotient(Wide p,Wide q) {
    require(0<=p && p<q && q<(Wide(1)<<87));
    constexpr Int base=Int(1)<<27;
    Wide x=p*base;
    Int hi=Int(x/q);
    x=(x%q)*base;
    return {hi*base+Int(x/q),x%q};
}

struct Interval { Int lo, hi; };
struct State {
    int next[4]{};
    Interval tail[2];
};
vector<State> grammar;

struct Side {
    int len, state;
    Int a, b, c, d;
    Interval low, high;
    Side* child[4]{};
    const Side* parent = nullptr;

    // Evaluate the prefix on the interval of one legal continuation.
    Interval evaluate(Interval x) const {
        if (len % 2) swap(x.lo, x.hi);
        auto at = [&](Int t, bool up) {
            Wide p = Wide(a)*t + Wide(b)*unit;
            Wide q = Wide(c)*t + Wide(d)*unit;
            auto [f,rem]=quotient(p,q);
            Int v=f+(up && rem!=0);
            Wide slack = up ? (rem==0 ? 0 : q-rem) : rem;
            if ((slack << marginBits) < q) v += up ? 1 : -1;
            return v;
        };
        return {at(x.lo, false), at(x.hi, true)};
    }

    Side(int len, int state, Int a, Int b, Int c, Int d)
        : len(len), state(state), a(a), b(b), c(c), d(d) {
        require(0 < d && d < dcap);
        require(0 <= a && a <= d && 0 <= b && b <= d && 0 <= c && c <= d);
        require(a*d-b*c == (len%2 ? -1 : 1));
        low = evaluate(grammar.at(state).tail[len%2]);
        high = evaluate(grammar.at(state).tail[1-len%2]);
        require(0 < low.lo && high.hi < unit && low.lo <= low.hi);
        require(low.lo <= high.hi && high.lo <= high.hi);
    }
    Int width() const { return high.hi-low.lo; }
};

deque<Side> arena;

Side* extend(Side* s, int k) {
    if (!s->child[k]) {
        int i = grammar[s->state].next[k];
        if (i < 0 || s->c+k*s->d >= dcap) return nullptr;
        arena.emplace_back(s->len+1, i, s->b, s->a+k*s->b, s->d, s->c+k*s->d);
        s->child[k] = &arena.back();
        s->child[k]->parent = s;
    }
    return s->child[k];
}

int visits;
const Side *X, *Y, *X0, *Y0;
Int front, best;

// Until the split, both versions of each arm use the same digits.
// Afterwards l and r retain upper bounds for the two low versions.
// Only the high versions can be extended in recursive calls.
void visit(Side* x, Side* y, const Side* x0, const Side* y0, int extra) {
    if (++visits > 32000 || x->high.hi+y->high.hi <= best ||
        x->low.lo+y->low.lo >= front) return;
    Int l = x0 ? x0->low.hi : 0, r = y0 ? y0->low.hi : 0;
    if (x->len+y->len >= common) {
        if (!l) {
            x0=x; y0=y;
            l = x->low.hi;
            r = y->low.hi;
        }
        if (x->low.lo+r >= front || y->low.lo+l >= front) return;
        if (x->high.hi+r <= front && y->high.hi+l <= front) {
            // The two mixed words stay below front. The splice reaches best.
            Int g = x->high.lo+y->high.lo;
            if(g > best) { X=x; Y=y; X0=x0; Y0=y0; best=g; }
            return;
        }
        if (extra >= 16) return;
        ++extra;
    }

    // These limits and branch choices affect only the search order or success.
    if (best > front && x->width()+y->width() < best-front) return;
    bool left = x->width() >= y->width();
    if (l && x->high.hi+r <= front) left = false;
    if (l && y->high.hi+l <= front) left = true;
    for (int alt=0;alt<2;++alt) {
        bool stepLeft = left ^ bool(alt);
        Side* s = stepLeft ? x : y;
        for (int i=1; i<=3; i++) {
            Side* z = extend(s, s->len%2 ? 4-i : i);
            if (z) visit(stepLeft ? z : x, stepLeft ? y : z, x0, y0, extra);
            if (best > front && visits > 2500) return;
        }
        if (best > front || visits > 16000) break;
    }
}

void project() {
    int n, nroots;
    Int start, stop;
    cin >> n >> nroots >> start >> stop;
    require(cin && n > 0 && n < 100 && nroots > 0 && nroots < 100);
    require(unit <= start && start < stop && stop < 2*unit);
    arena.clear();
    grammar.resize(n);
    for (auto& s : grammar) {
        for (int k=1; k<=3; k++) {
            cin >> s.next[k];
            require(cin && s.next[k] >= -1 && s.next[k] < n);
        }
        for (auto& v : s.tail) {
            cin >> v.lo >> v.hi;
            require(cin && 0 < v.lo && v.lo <= v.hi && v.hi < unit);
        }
    }
    map<string,Side*> stems;
    auto load = [&]() {
        string w;
        int i;
        Int a, b, c, d;
        cin >> w >> i >> a >> b >> c >> d;
        require(cin && w.size() >= 2 && w.size() < 100);
        if (!stems.count(w)) {
            arena.emplace_back(int(w.size()), i, a, b, c, d);
            stems[w] = &arena.back();
        }
        return stems[w];
    };
    vector<pair<Side*,Side*>> roots;
    for (int j=0; j<nroots; j++) {
        auto x = load();
        auto y = load();
        roots.emplace_back(x,y);
    }
    const auto keep = arena.size();
    int peak = 0, count = 0;
    Int total = 0;
    for (front=start; front<stop; front=best) {
        if (arena.size() > 220000) {
            while (arena.size() > keep) arena.pop_back();
            for (auto& s : arena) for (auto& z : s.child) z = nullptr;
        }
        best = front;
        X = Y = X0 = Y0 = nullptr;
        for (auto [x,y] : roots) {
            visits = 0;
            visit(x,y,0,0,0);
            total += visits;
            peak = max(peak,visits);
            if (best > front+unit/50000000) break;
        }
        if(best<=front) cerr << "stalled " << front << " after " << count << " stop " << stop << "\n";
        require(best > front && ++count <= 230000000 && arena.size() <= 900000);
    }
    cout << front << " " << count << " " << total << " " << peak << "\n";
}

int main() {
    cin >> common >> marginBits;
    require(cin && 12 <= common && common <= 28 && 1 <= marginBits && marginBits <= 32);
    project();
    string extra;
    require(!(cin >> extra));
}
