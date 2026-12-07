from pathlib import Path
src=Path(__file__).with_name("export_graph_prefilter.cpp")
s=src.read_text()
s=s.replace("std::vector<int> unavailable_prefix;", "std::vector<std::uint16_t> unavailable_prefix;")
s=s.replace("        unavailable_prefix.resize(", '        require(data.bins()<=65535,"prefix counter overflow");\n        unavailable_prefix.resize(')
a='if(Wide(x)*unit+Wide(ru)*y<0) return false;'
assert s.count(a)==1
s=s.replace(a,a+'''
              const auto xl=coarseL[33*au+at/step].lower-coarseL[33*bu+bt/step].upper;
              const auto yl=coarseR[33*av+at/step].lower-coarseR[33*bv+bt/step].upper;
              const auto rl=(yl<0?ratio.upper:ratio.lower);
              if(Wide(xl)*unit+Wide(rl)*yl>=0) return true;''')
s=s.replace('''            // One-sided rejection only: the old precise comparison runs
            // whenever this coarse upper bound does not settle negativity.''',
'''            // Outward absolute endpoint bounds can settle either sign.
            // Retain the old comparison for unresolved cancellation.''')
s=s.replace('''        auto start=std::chrono::steady_clock::now();
        std::uint64_t failures=0;''','''        auto start=std::chrono::steady_clock::now();
        counts=Counts{};
        std::uint64_t failures=0;''')
s=s.replace('''<<",\\"failed_cells\\":"<<failures<<"}\\n";''','''<<",\\"failed_cells\\":"<<failures<<"}\\n"<<std::flush;''')
anchor='''        audit::require(argc==4 || argc==6,'''
add='''        if(argc==4 && std::string(argv[3])=="--stream") {
            audit::Verifier verifier(argv[1],argv[2]);
            std::cout<<"ready\\n"<<std::flush;
            std::string folder;
            int first,last;
            while(std::cin>>folder) {
                if(folder=="quit") return 0;
                if(!(std::cin>>first>>last)) throw std::runtime_error("bad stream range");
                verifier.export_folder=folder;
                if(!verifier.run(first,last)) return 1;
            }
            return 0;
        }
'''
assert s.count(anchor)==1
s=s.replace(anchor,add+anchor)
assert '<<std::flush;\n        return failures==0;' in s
src.with_name("export_graph_two_sided.cpp").write_text(s)
