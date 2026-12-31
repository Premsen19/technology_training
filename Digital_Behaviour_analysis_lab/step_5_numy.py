import numpy as np
import csv

insta_minutes=[]
study_minutes=[]
with open("digital_behaviour.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        insta_minutes.append(int(row["Instagram_Minutes"]))
        study_minutes.append(int(row["Study_Minutes"]))

insta_minutes = insta_minutes[0:7]
study_minutes = study_minutes[0:7]

instagram = np.array(insta_minutes)
study = np.array(study_minutes)

print(instagram,study)

#total =np.sum(instagram)
total_instagram = instagram.sum()
average_instagram = instagram.mean()
maximum_instagram = instagram.max()
minimum_instagram = instagram.min()
instagram_days=len(instagram)

total_study = study.sum()
average_study = study.mean()
maximum_study = study.max()
minimum_study = study.min()
study_days=len(study)

print(f"Total Instagram Minutes: {total_instagram}")
print(f"Average Instagram Minutes: {average_instagram}")
print(f"Maximum Instagram Minutes: {maximum_instagram}")
print(f"Minimum Instagram Minutes: {minimum_instagram}")
print(f"Number of Days: {instagram_days}")

print(f"Total Study Minutes: {total_study}")
print(f"Average Study Minutes: {average_study}")
print(f"Maximum Study Minutes: {maximum_study}")
print(f"Minimum Study Minutes: {minimum_study}")
print(f"Number of Days: {study_days}")

print(instagram[0],instagram[-1],instagram[2])
print(instagram[0:3],instagram[-2:],instagram[1:4],instagram[::2])

i_hours = instagram / 60

#i_hours = np,round(i_hours,2)
i_hours = i_hours.round(2)

differencec = study - instagram

boolean = instagram[instagram>100]

