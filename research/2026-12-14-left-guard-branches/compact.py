"""Store menu references as indices rather than duplicated machine pointers."""
from pathlib import Path
import sys

s=Path(sys.argv[1]).read_text()
def once(old,new):
    global s
    assert s.count(old)==1,(old,s.count(old))
    s=s.replace(old,new)
once('struct Move { int child, lo, hi; const Axis *x,*y; };',
     'struct Move { uint16_t child, u, v; int16_t lo, hi; };\nstatic_assert(sizeof(Move)==10);')
once('    int a=k+int(floor(double(m.lo+(q==parts ? 0 : q))/parts));\n'
     '    int b=k+int(floor(double(m.hi+(q==parts ? parts-1 : q))/parts));',
     '    auto floor_div=[&](int x){return x<0 ? -1-((-1-x)/parts) : x/parts;};\n'
     '    int a=k+floor_div(m.lo+(q==parts ? 0 : q));\n'
     '    int b=k+floor_div(m.hi+(q==parts ? parts-1 : q));')
once('    for (int a=0; a<n; a++) for (int b=0; b<n; b++) {',
     '''    require(n*n<65536 && chart.extensions<65536 && 2*width*parts<32768, "compact bounds");
    graph.reserve(n*n);
    for (int a=0; a<n; a++) for (int b=0; b<n; b++) {''')
once('moves.push_back({x.state*n+y.state,lo,hi,&axes[a][p.left],&axes[b][p.right]});',
     'moves.push_back({uint16_t(x.state*n+y.state),uint16_t(p.left),uint16_t(p.right),int16_t(lo),int16_t(hi)});')
once('''        stable_sort(moves.begin(),moves.end(),[](const Move& a,const Move& b) {
            return a.x->size[0]*a.y->size[0] > b.x->size[0]*b.y->size[0];
        });''', '''        stable_sort(moves.begin(),moves.end(),[&](const Move& u,const Move& v) {
            return axes[a][u.u].size[0]*axes[b][u.v].size[0] >
                   axes[a][v.u].size[0]*axes[b][v.v].size[0];
        });
        moves.shrink_to_fit();''')
once('''            const auto& m=graph[g][i];
            if (stop''','''            const auto& m=graph[g][i];
            const auto &mx=axes[g/n][m.u], &my=axes[g%n][m.v];
            if (stop''')
once('''                const auto& m=graph[g][i];
                double l''','''                const auto& m=graph[g][i];
                const auto &mx=axes[g/n][m.u], &my=axes[g%n][m.v];
                double l''')
s=s.replace('m.x->','mx.').replace('m.y->','my.').replace('*m.x','mx').replace('*m.y','my')
print(s,end='')
