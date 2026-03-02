scores = (85, 92, 78, 90, 88)

#Average score
average = sum(scores) / len(scores)
print("Average:", average)

# 2Count scores above 85
count_above_85 = 0
for score in scores:
    if score > 85:
        count_above_85 += 1
print("Scores above 85:", count_above_85)

# 3Convert tuple to list
scores_list = list(scores)

# 4 Add new score
scores_list.append(95)

# 5Convert back to tuple
scores = tuple(scores_list)
print("Updated tuple:", scores)




inventory = [
    ("Laptop", 1200),
    ("Phone", 800),
    ("Tablet", 400),
    ("Headphones", 150)
]

for item in inventory:
    print("Product:", item[0])

most_expensive = max(inventory, key=lambda x: x[1])
print("Most expensive:", most_expensive)

total_value = 0
for item in inventory:
    total_value += item[1]
print("Total inventory value:", total_value)

inventory.append(("Monitor", 300))

inventory = [item for item in inventory if item[1] >= 200]

print("Updated inventory:", inventory)
