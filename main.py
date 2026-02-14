import matplotlib.pyplot as plt

blood_sugar_level_for_men = [113, 85, 90, 150, 149, 88, 93, 115, 135, 80, 77, 82, 129]
blood_sugar_level_for_women = [67, 98, 89, 120, 133, 150, 84, 69, 89, 79, 112, 120, 100]

type = [blood_sugar_level_for_men, blood_sugar_level_for_women]

colors = ['g', 'r']
lebel = ['Men', 'Women']
bins = [80, 100, 125, 150]
plt.ylabel("Blood Sugar Range")
plt.xlabel("Total no. of patients")

plt.hist(type, bins=bins, rwidth=0.95, color=colors,
            label=lebel, orientation="vertical")
plt.title("Blood Sugar level chart")
plt.legend()
plt.show()