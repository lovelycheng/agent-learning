import os
import glob
import re

root = "C:/Users/e-tong.cheng/AppData/Roaming/kimi-desktop/daimon-share/daimon/skills"
errors = []

for skill_dir in glob.glob(os.path.join(root, "mattpocock-*")):
    skill_md = os.path.join(skill_dir, "SKILL.md")
    skill_name = os.path.basename(skill_dir)
    
    if not os.path.isfile(skill_md):
        errors.append(f"{skill_name}: missing SKILL.md")
        continue
    
    with open(skill_md, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Parse frontmatter
    if not content.startswith("---"):
        errors.append(f"{skill_name}: missing frontmatter")
        continue
    
    end = content.find("---", 3)
    if end == -1:
        errors.append(f"{skill_name}: invalid frontmatter (no closing ---)")
        continue
    
    fm_text = content[3:end].strip()
    
    # Parse key: value pairs
    fm = {}
    for line in fm_text.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.match(r"^(\w+):\s*(.*)$", line)
        if match:
            key = match.group(1)
            val = match.group(2).strip().strip('"').strip("'")
            fm[key] = val
    
    if "name" not in fm:
        errors.append(f"{skill_name}: missing 'name' field")
    elif fm["name"] != skill_name:
        errors.append(f"{skill_name}: name mismatch (got '{fm['name']}')")
    
    if "description" not in fm:
        errors.append(f"{skill_name}: missing 'description' field")
    
    extra = set(fm.keys()) - {"name", "description"}
    if extra:
        errors.append(f"{skill_name}: extra fields: {extra}")

if errors:
    print("ERRORS:")
    for e in errors:
        print(f"  - {e}")
else:
    print("All skills passed validation!")
