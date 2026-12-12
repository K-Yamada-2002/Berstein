// Floating-point proposals only. No output of this program proves an exclusion.
#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

using namespace std;
using R = long double;
struct Interval { R a, b; };
constexpr Interval J{5.0L/19, 19.0L/24};

Interval add(int d, Interval t) {
    return {1/(d+t.b), 1/(d+t.a)};
}

Interval tail(const string& s) {
    Interval t = J;
    for (auto i = s.rbegin(); i != s.rend(); ++i) t = add(*i-'0', t);
    return t;
}

// Try the whole word between two infinite runs of 2s.
R padded_peak(const string& w) {
    R peak = 0, left = sqrtl(2.L)-1;
    R right[92];
    right[w.size()] = left;
    for (int j = int(w.size())-1; j >= 0; --j) right[j] = 1/(w[j]-'0'+right[j+1]);
    for (size_t i = 0; i < w.size(); ++i) {
        if (w[i]=='3') peak = max(peak, 3+left+right[i+1]);
        left = 1/(w[i]-'0'+left);
    }
    return peak;
}

struct Search {
    bool points;
    R eps;
    int cap;
    long long visits = 0;
    vector<pair<R,int>> events;
    vector<pair<R,string>> samples;

    void visit(const string& x, const string& y, Interval X, Interval Y, R lo, R hi) {
        if (++visits > cap) throw runtime_error("visit limit");
        const auto n = min(x.size(), y.size());
        if (x.compare(0,n,y,0,n)>0) return; // mirror symmetry
        lo = max(lo, 3+X.a+Y.a);
        hi = min(hi, 3+X.b+Y.b);
        if (hi < lo) return;
        const string w = string(x.rbegin(),x.rend())+"3"+y;
        if (w.size() >= 90) throw runtime_error("depth");
        Interval r[92];
        r[w.size()] = J;
        for (int i = int(w.size())-1; i >= 0; --i) r[i] = add(w[i]-'0', r[i+1]);
        Interval l = J;
        for (size_t i = 0; i < w.size(); ++i) {
            if (i != x.size() && w[i]=='3') lo = max(lo, 3+l.a+r[i+1].a);
            if (hi < lo) return;
            l = add(w[i]-'0',l);
        }
        if (X.b-X.a+Y.b-Y.a <= eps) {
            if (points) {
                R peak = padded_peak(w);
                if (peak >= lo-eps && peak <= hi+eps) samples.emplace_back(peak,w);
            } else {
                events.emplace_back(lo,1);
                events.emplace_back(hi,-1);
            }
            return;
        }
        for (char d : string("123")) {
            if (X.b-X.a >= Y.b-Y.a) visit(x+d, y, tail(x+d), Y, lo, hi);
            else visit(x, y+d, X, tail(y+d), lo, hi);
        }
    }

    void spans(int top) {
        using Region = tuple<int,R,R>;
        vector<Region> result;
        R lo, hi;
        while (cin >> lo >> hi) {
            events.clear();
            visit("","",J,J,lo,hi);
            sort(events.begin(),events.end());
            int count = 0;
            R last = lo;
            events.emplace_back(hi,0);
            for (auto [x,j] : events) {
                if (x-last >= eps/256) result.emplace_back(count,last,x);
                count += j;
                last = x;
            }
        }
        cerr << visits << " nodes " << result.size() << " sections\n";
        sort(result.begin(),result.end(),[](Region a, Region b) {
            if (get<0>(a) != get<0>(b)) return get<0>(a) < get<0>(b);
            return get<2>(a)-get<1>(a) > get<2>(b)-get<1>(b);
        });
        vector<R> used;
        for (auto [n,l,h] : result) {
            const R mid = (h+l)/2;
            if (n && any_of(used.begin(),used.end(),[&](R a){return abs(mid-a)<eps/2;})) continue;
            cout << n << " " << l << " " << h << "\n";
            used.push_back(mid);
            if (int(used.size()) >= top) break;
        }
    }

    void fill(R step) {
        long long choices = 0;
        R lo, hi;
        while (cin >> lo >> hi) {
            samples.clear();
            visit("","",J,J,lo,hi);
            sort(samples.begin(),samples.end());
            choices += samples.size();
            R last = lo;
            size_t i = 0;
            while (i < samples.size() && samples[i].first <= lo) ++i;
            while (last+step <= hi) {
                if (i == samples.size() || samples[i].first >= hi) {
                    cerr << "residual " << last << " " << hi << "\n";
                    break;
                }
                if (samples[i].first > last+step) {
                    cerr << "residual " << last << " " << samples[i].first << "\n";
                } else {
                    while (i+1 < samples.size() && samples[i+1].first < last+step) ++i;
                }
                last = samples[i].first;
                if (last < hi) cout << last << " " << samples[i].second << "\n";
                ++i;
            }
        }
        cerr << visits << " nodes " << choices << " choices\n";
    }
};

int main(int argc, char** argv) {
    cout << setprecision(21);
    cerr << setprecision(21);
    if (argc == 5 && string(argv[1]) == "spans") {
        Search{false,stold(argv[2]),stoi(argv[3]),0,{},{}}.spans(stoi(argv[4]));
    } else if (argc == 5 && string(argv[1]) == "points") {
        Search{true,stold(argv[4]),stoi(argv[2]),0,{},{}}.fill(stold(argv[3]));
    } else {
        cerr << "spans EPS CAP TOP or points CAP STEP EPS, reading LO HI pairs\n";
        return 1;
    }
}
