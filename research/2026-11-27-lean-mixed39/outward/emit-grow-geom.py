"""Derive the growing-separator index geometry from the fixed-64 proof.
Lean rechecks the resulting terms; this is just a source maintenance tool."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text().split("theorem between_map",1)[0]
s=s.replace("Berstein.OutwardSplice","Berstein.GrowingSplice")
s=s.replace("def blockLength (k : Nat) : Nat := 2*radius k + 67",
            "def sepLen (k : Nat) : Nat := 64+2*k\ndef blockLength (k : Nat) : Nat := 2*radius k + 3 + sepLen k")
s=s.replace("def start (k : Nat) : Nat := 2*k*k + 105*k",
            "def start (k : Nat) : Nat := 3*k*k + 104*k")
s=s.replace("unfold start blockLength radius","unfold start blockLength radius sepLen")
s=s.replace("List.replicate 64 (pq 2)","List.replicate (sepLen k) (pq 2)")
s=s.replace("radius k + 65","radius k + 1 + sepLen k")
# Linear goals involving the shape only need nonnegativity of sepLen.


s=s.replace("copied_length,blockLength]", "copied_length,blockLength,sepLen]")
s=s.replace("Only the padding\nselector and the 64-digit separator change.","The 64+2k separator grows with k.")
s=s.replace("· subst d; decide\n\ntheorem spliceDigits_at_offset", "· rw [h.2]; decide\n\ntheorem spliceDigits_at_offset")
s=s.replace("radius k + 1 + sepLen k := by simp [rightPart,copied_length]", "radius k + 1 + sepLen k := by simp [rightPart,copied_length]; omega")
print(s+"\nend Berstein.GrowingSplice\n")
