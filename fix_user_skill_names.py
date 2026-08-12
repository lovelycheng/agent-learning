import os
import glob

for root in [
    os.path.expanduser("~/.config/agents/skills"),
    os.path.expanduser("~/.kimi/skills"),
]:
    if not os.path.isdir(root):
        continue
    for skill_dir in glob.glob(os.path.join(root, "mattpocock-*")):
        skill_md = os.path.join(skill_dir, "SKILL.md")
        skill_name = os.path.basename(skill_dir)
        if not os.path.isfile(skill_md):
            continue
        with open(skill_md, "r", encoding="utf-8") as f:
            content = f.read()
        import re
        new_content = re.sub(r"^(name:\s*)\S+", f"\\g<1>{skill_name}", content, flags=re.MULTILINE)
        with open(skill_md, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Fixed: {skill_name} in {root}")

print("Done!")
