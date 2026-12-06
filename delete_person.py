import os
import csv

name=input("Enter the person name to delete: ").replace(" ","").lower()

csv_path="faces/Users.csv"
folder="faces/user"

with open(csv_path,"r") as file:
    users=next(csv.reader(file))

if name not in users:
    print("Person not found")
else:
    users.remove(name)

    with open(csv_path,"w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(users)

    deleted=0

    for filename in os.listdir(folder):
        if filename.lower().startswith(name+"."):
            os.remove(os.path.join(folder,filename))
            deleted+=1

    print(name,"deleted successfully")
    print("Images deleted:",deleted)