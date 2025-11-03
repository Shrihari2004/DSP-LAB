import re,sys
pats = {
 "eval":r"\beval\s*\(","exec":r"\bexec\s*\(","hardcoded":r"(password|secret|api_key)\s*=\s*['\"].+?['\"]",
 "pickle":r"\bpickle\.(load|loads)\(","shell":r"\bsubprocess\..*shell\s*=\s*True"
}
# read from file if given, otherwise read pasted stdin
s = open(sys.argv[1],encoding="utf-8",errors="ignore").read() if len(sys.argv)>1 else (print("Paste code, finish with Ctrl+D (Linux/Mac) or Ctrl+Z+Enter (Win):"), sys.stdin.read())[1]
for name,pat in pats.items():
    for m in re.finditer(pat, s, flags=re.I):
        ln = s.count("\n", 0, m.start()) + 1
        print(f"{name}: line {ln}: {s.splitlines()[ln-1].strip()[:120]}")