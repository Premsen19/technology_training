import csv


APP = "Instagram"

min_spent=[]
with open("digital_behaviour.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row=int(row["Instagram_Minutes"])
        min_spent.append(row)

min_spent = min_spent[0:7]

total = sum(min_spent)

average = total // len(min_spent)

highest = max(min_spent)

lowest = min(min_spent)

cnt=0;
for i in min_spent:
    if i > average:
        cnt+=1

print(f"total_minutes : {total} ")
print(f"average_minutes : {average} ")
print(f"highest_day : {highest} ")
print(f"lowest_day : {lowest} ")
print(f"count : {cnt} ")