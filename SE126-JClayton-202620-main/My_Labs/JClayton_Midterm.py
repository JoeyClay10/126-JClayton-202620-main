#JOEY CLAYTON 
#2-7-2026

#MIDTERM EXAM

#PROMPT: 

#---IMPORT--------------
import csv
#---FUNCTIONS-----------

#---Dictionary----------
first = []
last = []
email = []
dept = []
ext = []

print("Welcome to the Employee Database!")

with open('westeros.csv') as csvfile:
    file = csv.reader(csvfile)
    for row in file:
        if len(row) < 5:   
            continue
        first.append(row[0])
        last.append(row[1])
        email.append(row[2])
        dept.append(row[3])
        ext.append(row[4])

print("\nFirst\tLast\tEmail\t\t\tDepartment\tExtension\n")
for i in range(0, len(first)):
    print(f"{first[i]}\t{last[i]}\t{email[i]}\t{dept[i]}\t {ext[i]}")
    print("-"*100)

print("\nTotal Employees:", len(first))

newfile = open('bastards.csv', 'w')
for i in range(0, len(first)):
    newfile.write(f"{first[i]}\t{last[i]}\t{email[i]}\t{dept[i]}\t{ext[i]}\n")
newfile.close()

#---EMPLOYEE SEARCH----------
print("\nEMPLOYEE SEARCH")
answer = input("Would you like to search? [Y/N]: ").upper()
while answer == "Y":
    print("\t~Search Menu~")
    print("1. Search by Email")
    print("2. Search by Department")
    print("3. EXIT")

    search = input("Enter your search type [1-3]: ")
    if search == "1":
        print("\tEMAIL SEARCH~")
        found = -1
        search = input("Enter the email you're looking for: ")
        for i in range(0, len(email)):
            if search.upper() == email[i].upper():
                found = i
        if found != -1:
            print(f"Your search for {search} their data: ")
            print(f"{first[found]:10} {last[found]:10} {email[found]:25} {dept[found]:15} {ext[found]}")
        else:
            print(f"Your search for {search} nothing found!")
            print("Error!")
    elif search == "2":
            print("\tDEPARTMENT NAME SEARCH~")
            found = False
            search = input("Enter the department name you're looking for: ")
            for i in range(0, len(dept)):
                if search.upper() == dept[i].upper():
                    found = True
            if found == True:
                print(f"Your search for {search} their data: ")
                for i in range(0, len(dept)):
                    if search.upper() == dept[i].upper():
                        print(f"{first[i]:10} {last[i]:10} {email[i]:25} {dept[i]:15} {ext[i]}")
            else:
                print(f"Your search for {search} nothing found!")
                print("Error!")
    elif search == "3":
        print("\t~EXIT~")
        answer = "x"    
    else:
        print("\t!Error!")

print("\nAll Hail the King of the North!")
