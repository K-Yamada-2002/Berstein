"""Grid-free exclusions and one bounded search over full width-chart masks."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import subprocess
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from check import levels, Chart
sys.path.pop(0)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    with TemporaryDirectory() as path:
        tmp=Path(path)
        chart,full=tmp/"chart",tmp/"full"
        c=Chart(tuple(levels.words("cp35")),6,40,"1.5",memory=1)
        assert c.n==78 and c.group==""
        c.write(chart,48)
        full.write_text("0 40\n"*(2*c.n*c.n*c.width))
        for file in (HERE/"mass.cpp",levels.WIDTH/"eliminate.cpp"):
            subprocess.run([os.environ.get("CXX","c++"),"-std=c++17","-O3",file,
                            "-o",tmp/file.stem],check=True)
        tests=[]
        for band,ratios in [(26,(1550,1300,1150)),(0,(1050,1020,1001))]:
            for d,r in zip((4,6,8),ratios):
                z=json.loads(subprocess.check_output([tmp/"mass",chart,full,
                                                      str(d),str(r),str(band)]))
                assert z["maxima"][-1]<z["unit"]
                tests.append(z)
        counts=json.loads(subprocess.check_output([tmp/"eliminate",chart,full,"4","middle"]))
        assert len(counts)==17 and counts[-1]==0
        print(json.dumps(dict(chart=sha256(chart.read_bytes()).hexdigest(),
                              initial=2*c.n*c.n*c.width*c.grid,grid=counts,mass=tests),indent=2))


if __name__=="__main__":
    main()
