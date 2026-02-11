# Joey Clayton Jr
# LAB 3
# 1-23-2026

#Program Prompt: Rewrite the Voter Registration Lab utilizing the data from the file voters.csv.  Store the field data into respective 1D lists, and then process the lists to determine the 4 final output values (make sure they are clearly labeled!). This final solution should have NO input() statements and when the console is ran it should print all 4 totals (you may reprint the data from the lists/fie if you would like)  Use your original Voter Registration Lab (or the solution file!) as starter code, but edit it to connect to a file and store data into lists, then use a for loop to process each voter and their data to find the 4 totals.

 
#--Import----------------------------------------------------------------
import csv
#---FUNCTIONS------------------------------------------------------------

#Variable Dictionary:
numberId = []
ageOfPerson = []
regvoters = []
voted = []

notEli = 0
ofAgeNotReg = 0
ofAgeNotVote = 0
Vote = 0

total_records = 0

print("\nWelcome to My LAB 3\n")
print("-" * 40)
print(f"{'ID':10}{'Age':10}{'Reg':10}{'Voted':10}")
print("-" * 40)
#---MAIN CODE------------------------------------------------------------

with open("voters_202040.csv") as csvfile:
        file = csv.reader(csvfile)

        for rec in file:
            total_records += 1  
            
            numberId.append(rec[0])
            ageOfPerson.append(int(rec[1]))
            regvoters.append(rec[2])
            voted.append(rec[3])

            print(f"{rec[0]:10}{rec[1]:10}{rec[2]:10}{rec[3]:10}")
            print("-" * 40)

#-----PROCESS LISTS TO GET TOTALS----------------------------------------
for i in range(total_records):
    age = ageOfPerson[i]
    reg = regvoters[i]
    vote = voted[i]

    if age < 18:
        notEli += 1
    elif age >= 18 and reg == "N":
        ofAgeNotReg += 1
    elif age >= 18 and reg == "Y" and vote == "N":
        ofAgeNotVote += 1
    elif age >= 18 and reg == "Y" and vote == "Y":
        Vote += 1

#----------------Disconncet From File------------------------------------

# ---RESULTS------------------------------------------------------------
print(f"\nTotal Records Processed: {total_records}")
print(f"Total Not Eligible to Vote (Under Age Of 18): {notEli}")
print(f"Total Of Age but Not Registered to Vote: {ofAgeNotReg}")
print(f"Total Of Age Registered but Did Not Vote: {ofAgeNotVote}")
print(f"Total Of Age Registered and Voted: {Vote}")
print("\nThank you for using My LAB 3\n")
