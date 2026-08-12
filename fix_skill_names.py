import os
import glob

skills_root = "C:/Users/e-tong.cheng/AppData/Roaming/kimi-desktop/daimon-share/daimon/skills"

for skill_dir in glob.glob(os.path.join(skills_root, "mattpocock-*")):
    skill_md = os.path.join(skill_dir, "SKILL.md")
    skill_name = os.path.basename(skill_dir)
    
    if not os.path.isfile(skill_md):
        continue
    
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Replace name: xxx with name: <directory-name>
    import re
    new_content = re.sub(
        r"^(name:\s*)\S+",
        f"\\g<1>{skill_name}",
        content,
        flags=re.MULTILINE
    )
    
    with open(skill_md, "w", encoding="utf-8") as f:
        f.write(new_content)
    
    print(f"Fixed: {skill_name}")

print("Done!")
