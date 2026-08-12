import os
import glob
import re

roots = [
    "C:/Users/e-tong.cheng/AppData/Roaming/kimi-desktop/daimon-share/daimon/skills",
    os.path.expanduser("~/.config/agents/skills"),
    os.path.expanduser("~/.kimi/skills"),
]

for root in roots:
    if not os.path.isdir(root):
        continue
    for skill_dir in glob.glob(os.path.join(root, "mattpocock-*")):
        skill_md = os.path.join(skill_dir, "SKILL.md")
        if not os.path.isfile(skill_md):
            continue
        with open(skill_md, "r", encoding="utf-8") as f:
            content = f.read()
        
        original = content
        # Remove disable-model-invocation lines
        content = re.sub(r"^disable-model-invocation:.+\n", "", content, flags=re.MULTILINE)
        # Remove argument-hint lines
        content = re.sub(r"^argument-hint:.+\n", "", content, flags=re.MULTILINE)
        
        if content != original:
            with open(skill_md, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Fixed: {os.path.basename(skill_dir)} in {root}")

print("Done!")
