import pandas as pd
import matplotlib.pyplot as plt

skills = pd.read_csv("skills.csv")
skills["gap"] = skills["target"] - skills["current"]

sorted_skills = skills.sort_values("gap", ascending=False)
print(sorted_skills)

plt.bar(sorted_skills["skill"], sorted_skills["gap"])
plt.xlabel("Skill")
plt.ylabel("Gap")
plt.title("Skills gap")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("gap.png")
print("Saved gap.png")