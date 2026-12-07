from pathlib import Path
src=Path(__file__).with_name('export_graph_two_sided.cpp')
s=src.read_text()
start=s.index('    std::vector<std::uint16_t> unavailable_prefix;')
s=s[:start]+s[start:].replace('    std::vector<std::uint16_t> unavailable_prefix;',
'''    std::vector<std::uint64_t> unavailable_words;
    int unavailable_stride=0;''',1)
a=s.index('        require(data.bins()<=65535,')
b=s.index('        for(auto band:data.bands)',a)
s=s[:a]+'''        unavailable_stride=(data.bins()+63)/64;
        unavailable_words.resize(std::size_t(data.states)*data.states*data.types*unavailable_stride);
        for(int geometry=0;geometry<data.states*data.states;++geometry)
            for(int k=0;k<data.bins();++k)
                for(int t=0;t<data.types;++t)
                    if(!alive[index(geometry,k,t)]) {
                        std::size_t start=(std::size_t(geometry)*data.types+t)*unavailable_stride;
                        unavailable_words[start+k/64]|=std::uint64_t(1)<<(k%64);
                    }
'''+s[b:]
a=s.index('        std::size_t start=(std::size_t(geometry)*data.types+type)*(data.bins()+1);')
b=s.index('\n    }',a)
s=s[:a]+'''        std::size_t start=(std::size_t(geometry)*data.types+type)*unavailable_stride;
        const int f=first/64,l=last/64;
        const std::uint64_t keepLeft=~std::uint64_t(0)<<(first%64);
        const std::uint64_t keepRight=~std::uint64_t(0)>>(63-(last%64));
        if(f==l) return (unavailable_words[start+f] & keepLeft & keepRight)==0;
        if((unavailable_words[start+f] & keepLeft)!=0 ||
           (unavailable_words[start+l] & keepRight)!=0) return false;
        for(int w=f+1;w<l;++w) if(unavailable_words[start+w]!=0) return false;
        return true;'''+s[b:]
src.with_name('export_graph_packed_bins.cpp').write_text(s)
