#Week 6 In Class Lab: Binary Search Intro


import csv 

library_nums = []     #the ONLY ORDERED field
titles = []
authors = []
genres =[]
pages = []

with open("library_books.csv") as csvfile:
    file = csv.reader(csvfile)

    for rec in file: 
        library_nums.append(rec[0])
        titles.append(rec[1])
        authors.append(rec[2])
        genres.append(rec[3])
        pages.append(rec[4])

print(f"{'LIB#':5}  {'TITLE':25}  {'AUTHOR':15}  {'GENRE':20}  {'PAGES':5}")
print("--------------------------------------------------------------------------------")
for i in range(0, len(library_nums)):
    print(f"{library_nums[i]:5}  {titles[i]:25}  {authors[i]:15}  {genres[i]:20}  {pages[i]:5}")
print("--------------------------------------------------------------------------------")

#SEQUENTIAL SEARCH: allow a user to search for a speciifc title 
#titles[] is NOT ordered

found = []
search_title= input("Which title are you looking for? ")
seq_count = 0

for i in range(0, len(titles)):
    seq_count += 1
    
    if search_title.lower() in titles[i].lower():
        found.append(i)

print(f"SEARCH ITERATIONS: {seq_count}")
if not found:
    #found list is still empty, meaning no matches to our search term were found
    print(f"Sorry, your search for {search_title} was NOT found :[")
else:
    print(f"Yay, your search for {search_title} was FOUND :]")
    
    print(f"{'LIB#':5}  {'TITLE':25}  {'AUTHOR':15}  {'GENRE':20}  {'PAGES':5}")
    print("--------------------------------------------------------------------------------")
    for i in range(0, len(found)): #found is a LIST of locations (indexes)
        print(f"{library_nums[found[i]]:5}  {titles[found[i]]:25}  {authors[found[i]]:15}  {genres[found[i]]:20}  {pages[found[i]]:5}")
    print("--------------------------------------------------------------------------------")


#BINARY SEARCH: must be performed on ORDERED lists (library_nums)
search_num= input("Enter the LIB# you are searching for: ")
min = 0 
max = len(library_nums) - 1
mid = int((min + max) / 2) 

bin_count = 0

while min < max and search_num != library_nums[mid]:
    bin_count += 1
    if search_num < library_nums[mid]:
       
        max = mid - 1
    else:
        
        min = mid + 1

    mid = int((min + max) / 2) 
    

print(f"BINARY SEARCH ITERATIONS: {bin_count}")

if search_num == library_nums[mid]:
    print(f"Your search for {search_num} was FOUND :]")
    print(f"{'LIB#':5}  {'TITLE':25}  {'AUTHOR':15}  {'GENRE':20}  {'PAGES':5}")
    print("--------------------------------------------------------------------------------")
    print(f"{library_nums[mid]:5}  {titles[mid]:25}  {authors[mid]:15}  {genres[mid]:20}  {pages[mid]:5}")
    print("--------------------------------------------------------------------------------")

else:
    print(f"Sorry, your search for {search_num} was NOT found :[")

print(f"\nSequential Search Count {seq_count} iterations.")
print(f"Binary Search Count {bin_count} iterations.")