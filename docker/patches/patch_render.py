from pathlib import Path

p = Path("/usr/local/lib/python3.13/dist-packages/kibot/out_render_3d.py")
s = p.read_text()

replacements = [
    (
        "'--preset', '_kibot_preset',",
        "'--preset', 'follow_pcb_editor' if self.force_stackup_colors else '_kibot_preset',"
    ),
    (
        "'--pan', f\"{self.move_x},{self.move_y},{self.zoom}\",",
        "'--pan', f\"{self.move_x},{self.move_y},0\",\n"
        "               '--zoom', str(0.75 ** (-self.zoom)),"
    ),
    (
        "# if self.force_stackup_colors:\n"
        "        #     cmd.append('--use-board-stackup-colors')",
        "if self.force_stackup_colors:\n"
        "            cmd.append('--use-board-stackup-colors')"
    )
]

for old, new in replacements:
    if s.count(old) != 1:
        raise RuntimeError(f"Unexpected source: {old}")
    s = s.replace(old, new, 1)

compile(s, str(p), "exec")
p.write_text(s)

print("Render patch applied successfully")
