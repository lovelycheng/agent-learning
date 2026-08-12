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
        
        # Remove disable-model-invocation line from frontmatter
        new_content = re.sub(
            r"^(---\n.*?)(disable-model-invocation:.*?\n)(.*?\n---)",
            r"\g<1>\g<3>",
            content,
            flags=re.DOTALL
        )
        
        if new_content != content:
            with open(skill_md, "w", encoding="utf-8") as f:
                f.write(new_content)
            print(f"Fixed frontmatter: {os.path.basename(skill_dir)} in {root}")

print("Done!")
