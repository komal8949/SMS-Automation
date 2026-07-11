import re
def normalize(n):
 s=str(n).strip().replace(" ","")
 if s.startswith("+91"): s=s[3:]
 if re.fullmatch(r"[6-9]\d{9}",s): return "+91"+s
 return None
