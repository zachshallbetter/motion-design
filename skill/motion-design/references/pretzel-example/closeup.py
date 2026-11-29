import sys, importlib
from PIL import Image
M=importlib.import_module(sys.argv[1]); M.collect(); M.BURSTS_F=sorted(set(M.rec))
if hasattr(M,'rec2'): M.CHZ_F[:]=sorted(set(M.rec2))
fs=[int(a) for a in sys.argv[3:]]
sh=Image.new("RGB",(len(fs)*486,864),"white")
for i,f in enumerate(fs): sh.paste(M.scene(f).resize((486,864),Image.LANCZOS),(i*486,0))
sh.save(sys.argv[2],quality=88)
