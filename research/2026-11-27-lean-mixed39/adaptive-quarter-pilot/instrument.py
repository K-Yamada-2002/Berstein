"""Add a diagnostic for just the fixed example without changing any checks."""
from pathlib import Path
import sys
text = Path(sys.argv[1]).read_text()
signature = '    Mask check_chain(int a, int b, const vector<Hop>& path) const {'
assert text.count(signature) == 1 and text.count('int main(int argc,char **argv)') == 1
text = text[:text.index('int main(int argc,char **argv)')]
text = text.replace(signature, '    void emit(const vector<Hop>& path) const;\n'+signature)
text = text.replace(signature, signature+'\n        if (g==0 && k==-102 && a==28 && b>=29) emit(path);')
print(text)
print(Path(__file__).with_name('export-body.inc').read_text())
