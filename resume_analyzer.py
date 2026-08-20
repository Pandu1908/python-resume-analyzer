resume = input("Paste your resume text:\n").lower()

skills = [
    "python",
    "java",
    "sql",
    "html",
    "css",
    "javascript",
    "react",
    "machine learning",
    "data analysis",
    "git",
    "github",
    "tableau",
    "power bi"
]

found = []
missing = []

for skill in skills:
    if skill in resume:
        found.append(skill)
    else:
        missing.append(skill)

print("\n===== RESUME ANALYSIS =====")

print("\nSkills Found:")
for skill in found:
    print("✓", skill)

print("\nSkills Missing:")
for skill in missing:
    print("-", skill)

score = (len(found) / len(skills)) * 100

print("\nResume Skill Score:", round(score, 2), "%")
