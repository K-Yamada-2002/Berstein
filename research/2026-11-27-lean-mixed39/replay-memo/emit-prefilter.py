from pathlib import Path
s=Path('export-perf/export_graph_view.cpp').read_text()
s=s.replace('    std::ofstream witness_stream;', '''    std::ofstream witness_stream;
    std::vector<Range> coarseL,coarseR;
    bool coarseOK=false;
    static constexpr Integer step=unit/32;
    void coarsePrepare(int g) {
      if(!coarseOK) return;
      auto build=[&](const Side& side,std::vector<Range>& out) {
        out.resize(side.transitions.size()*33);
        for(std::size_t i=0;i<side.transitions.size();++i) {
          const auto& e=side.transitions[i];
          if(e.state<0)continue;
          const auto x=side.differences[std::size_t(e.endpoint[0])*side.tails.size()+side.anchor];
          const auto y=side.differences[std::size_t(e.endpoint[1])*side.tails.size()+side.anchor];
          for(int t=0;t<=32;++t) {
            out[33*i+t]={
              floor_quotient(Wide(32-t)*x.lower+Wide(t)*y.lower,32),
              ceil_quotient(Wide(32-t)*x.upper+Wide(t)*y.upper,32)};
          }
        }
      };
      build(data.sides[g/data.states],coarseL);
      build(data.sides[g%data.states],coarseR);
    }''')
s=s.replace('knots.erase(std::unique(knots.begin(),knots.end()),knots.end());','''knots.erase(std::unique(knots.begin(),knots.end()),knots.end());
        coarseOK=std::all_of(knots.begin(),knots.end(),[](Integer x){return 0<=x && x<=unit && x%step==0;});''')
s=s.replace('''            ++counts.endpoint_tests;
            Range a=endpoint_difference''','''            ++counts.endpoint_tests;
            // One-sided rejection only: the old precise comparison runs
            // whenever this coarse upper bound does not settle negativity.
            if(coarseOK) {
              const auto x=coarseL[33*au+at/step].upper-coarseL[33*bu+bt/step].lower;
              const auto y=coarseR[33*av+at/step].upper-coarseR[33*bv+bt/step].lower;
              const auto ru=(y<0?ratio.lower:ratio.upper);
              if(Wide(x)*unit+Wide(ru)*y<0) return false;
            }
            Range a=endpoint_difference''')
s=s.replace('std::uint64_t failures=0;\n        for(int geometry=begin;geometry<end;++geometry) {',
            'std::uint64_t failures=0;\n        for(int geometry=begin;geometry<end;++geometry) {\n            coarsePrepare(geometry);')
Path('export-perf/export_graph_prefilter.cpp').write_text(s)
