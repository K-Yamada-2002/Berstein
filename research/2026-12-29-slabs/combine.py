"""Project separately for each possible child ratio in a restart offer."""
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent


def combine(code):
    a=code.index("        // Intersect all possible normalized bands")
    b=code.index("        sweep(sweep,l,0,D);\n",a)+len("        sweep(sweep,l,0,D);\n")
    code=code[:a]+(HERE/"slabs.hpp").read_text()+code[b:]
    a=code.index("    Int project(Wide x,Wide y,bool upper)const{")
    b=code.index("        Int t=upper==",a)
    return code[:b]+'''        return project_at(x,y,upper,ratio);
    }
    static Int project_at(Wide x,Wide y,bool upper,Range ratio){
'''+code[b:]


if __name__=="__main__":
    src,dest=map(Path,sys.argv[1:])
    dest.write_text(combine(src.read_text()))
