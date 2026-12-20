# -*- coding: utf-8 -*-
import os, re, subprocess, sys, tempfile, shutil

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dirs = [os.path.join(DOCS, "realg"), os.path.join(DOCS, "realg", "GameVM")]
blocks = []
for d in dirs:
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".md"):
            continue
        text = open(os.path.join(d, fn), encoding="utf-8").read()
        for i, m in enumerate(re.finditer(r"```lua\n(.*?)```", text, re.S)):
            blocks.append((os.path.join(os.path.basename(d), fn), i, m.group(1)))

outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lua_blocks")
if os.path.isdir(outdir):
    shutil.rmtree(outdir)
os.makedirs(outdir)
for idx, (src, i, code) in enumerate(blocks):
    with open(os.path.join(outdir, "%04d.lua" % idx), "w", encoding="utf-8") as f:
        f.write(code)
with open(os.path.join(outdir, "index.txt"), "w", encoding="utf-8") as f:
    for idx, (src, i, code) in enumerate(blocks):
        f.write("%04d\t%s#%d\n" % (idx, src, i))

lua = r'''local dir = arg[1]
local index = {}
for line in io.lines(dir .. "/index.txt") do
    local id, src = line:match("^(%d+)\t(.*)$")
    if id then index[id] = src end
end
local bad = 0
for id, src in pairs(index) do
    local path = dir .. "/" .. id .. ".lua"
    local fn, err = loadfile(path)
    if not fn then
        bad = bad + 1
        print("SYNTAX " .. id .. " " .. src .. " :: " .. tostring(err))
    end
end
print("blocks=" .. tostring(#index == 0 and 0 or 0))
'''
# fix block count
lua = lua.replace('print("blocks=" .. tostring(#index == 0 and 0 or 0))', 'print("done")')
script = os.path.join(outdir, "check.lua")
open(script, "w", encoding="utf-8").write(lua)
res = subprocess.run([r"C:\Users\dnlsa\AppData\Local\Programs\LuaJIT\bin\luajit.exe", script, outdir],
                     capture_output=True, text=True, encoding="utf-8", errors="replace")
print(res.stdout)
print(res.stderr)
print("total blocks", len(blocks))
