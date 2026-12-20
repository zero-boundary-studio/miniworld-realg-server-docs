import os, re, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)
SRC = os.path.join(DOCS, "realg", "managers")
TMP = os.path.join(HERE, "_extra_blocks")
if os.path.isdir(TMP):
    shutil.rmtree(TMP)
os.makedirs(TMP)
blocks = []
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".md"):
        continue
    t = open(os.path.join(SRC, fn), encoding="utf-8").read()
    for m in re.finditer(r"```lua\n(.*?)```", t, re.S):
        blocks.append((fn, m.group(1)))
for i, (fn, code) in enumerate(blocks):
    open(os.path.join(TMP, "%04d.lua" % i), "w", encoding="utf-8").write(code)
lua = '''
local bad=0
for i=0,9999 do
  local p=string.format("_extra_blocks/%04d.lua",i)
  local f=io.open(p)
  if not f then break end
  f:close()
  local fn,err=loadfile(p)
  if not fn then bad=bad+1; print("SYNTAX",i,err) end
end
print("bad="..bad)
'''
open(os.path.join(TMP, "chk.lua"), "w", encoding="utf-8").write(lua)
res = subprocess.run([r"C:\Users\dnlsa\AppData\Local\Programs\LuaJIT\bin\luajit.exe", "chk.lua"],
                     cwd=TMP, capture_output=True, text=True, encoding="utf-8", errors="replace")
print(res.stdout)
print(res.stderr)
print("blocks", len(blocks))
