from pathlib import Path
p=Path('shard-resume-bounded.cpp');s=p.read_text();assert s.count('{64,16,4,1}')==1;Path('shard-resume-32.cpp').write_text(s.replace('{64,16,4,1}','{32,16,4,1}'))
