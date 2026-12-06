from pathlib import Path
import sys
i,o=sys.argv[1:]
s=Path(i).read_text()
old='''        Range factor=quotient(right.derivative,left.derivative);
        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};'''
new='''        Range ratio{data.grid[parent].lower,data.grid[parent+1].upper};
        // Compare the rational factor with the grid before scaling it to
        // a dyadic integer. The previous check after quotient remains.
        // If this rejects, even the unrounded factor enclosure violates
        // the grid boundary test, so the prior rejection was necessary.
        if(Wide(ratio.lower)*right.derivative.lower<Wide(data.grid.front().upper)*left.derivative.upper ||
           Wide(ratio.upper)*right.derivative.upper>Wide(data.grid.back().lower)*left.derivative.lower)return false;
        Range factor=quotient(right.derivative,left.derivative);'''
assert s.count(old)==1
Path(o).write_text(s.replace(old,new))
