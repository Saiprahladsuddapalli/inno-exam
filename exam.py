import pandas as pd 

with open("library_records.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

text = "".join(lines)

print("/n==========================Task1===============================================")

for line in lines:
    print(line.strip())
print("\nTotal Number of Lines :", len(lines))


print("/n==========================Task2===============================================")

header=[]
for line in lines:
    line=line.strip()

    if ("SECTION" in line and ":" in line ):
        header.append(line) 

for i, SECTION in enumerate(header, start=1):
    print(f"{i}. {SECTION}")


print("/n==========================Task3===============================================")
sections = {}
current_section = None

for line in lines:
    line = line.strip()

    if "SECTION" in line and ":" in line:
        current_section = line
        sections[current_section] = []

    elif current_section and line:
        sections[current_section].append(line)

for section, records in sections.items():
    print(section)
    print("Number of Records :", len(records))
    print()



print("/n==========================REG(emails)===============================================")

import re 
emails=re.findall(r'[\w\.-]+@[\w\.-]+',text)

unique_email = sorted(set(emails))

for emails in unique_email:
    print(emails)

print("/n==========================Rex(numberes)===============================================")
phone_numbers = r'Name:\s*(.*?)\s*\|.*?Phone:\s*(\d{10})'
phone= re.findall(phone_numbers,text) 
for name, phone in phone:
    print(f"name:"  ,{name})
    print(f"number:" ,{phone})

print("/n==========================Rex(date and time)===============================================")
from datetime import datetime

dates=re.findall(r'\d{4}-\d{2}-\d{2}', text)
unique_dates = sorted(set(dates))
for date in unique_dates:
    print(date)

date_objects = [datetime.strptime(date, "%Y-%m-%d") for date in unique_dates]
date_objects.sort()
print("/n oldest date:", date_objects[0].strftime("%Y-%m-%d"))
print("/n recent date:", date_objects[-1].strftime("%Y-%m-%d"))



print("/n==========================transaction details)===============================================")
pattern = (r'Transaction ID:\s*(\d+)\s*\|.*?
            member:\s*([\d.]+)\s*\|.*?
            Date:\s*(\d{4}-\d{2}-\d{2})'