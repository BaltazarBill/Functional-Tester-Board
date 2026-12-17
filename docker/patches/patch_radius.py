from pathlib import Path

p = Path("/usr/local/lib/python3.13/dist-packages/kibot/kicad/v6_sch.py")
src = p.read_text(encoding="utf-8")

start = src.index("class DrawRectangleV6(object):")
end = src.index("\nclass DrawCurve(", start)

block = src[start:end]

changes = [
    (
        "        self.end = None\n",
        "        self.end = None\n"
        "        self.radius = None\n"
    ),
    (
        "            elif i_type == 'stroke':\n",
        "            elif i_type == 'radius':\n"
        "                rectangle.radius = i[1]\n"
        "            elif i_type == 'stroke':\n"
    ),
    (
        "        data.append(_symbol('end', [self.end.x, self.end.y]))\n",
        "        data.append(_symbol('end', [self.end.x, self.end.y]))\n"
        "        if self.radius is not None:\n"
        "            data.append(_symbol('radius', [self.radius]))\n"
    )
]

for old, new in changes:
    if block.count(old) != 1:
        raise RuntimeError("Unexpected KiBot source code")
    block = block.replace(old, new, 1)

patched = src[:start] + block + src[end:]
compile(patched, str(p), "exec")
p.write_text(patched, encoding="utf-8")

print("KiBot rectangle radius patch applied successfully.")
