from pathlib import Path
import json,sys
p=Path(sys.argv[1]);b=json.load(open(p/'binding.json'));j={'source':str(Path(__file__).with_name('language.json').resolve()),'guard_method':'delta','roots':[{'pair':['1122121','1211122'],'row':b['row'],'atom':b['atom'],'guaranteed':b['band']}]};(p/'roots.json').write_text(json.dumps(j,indent=2)+'\n')
