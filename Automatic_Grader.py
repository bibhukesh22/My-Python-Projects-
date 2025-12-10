key = list(input("Answer key").split())
students =[]
m = int(input())

for i in range(m):
    data = input("name and grades").split()
    name = data[0]
    grades = data[1:]
    students.append([name,grades])
    count=0
    
    for j in range(len(grades)):
        if grades[j]==key[j]:
            count+=1
    marks=f"{count}/5"
    percentage = count/5 * 100
    print(name,marks,percentage)
     






















        
       
        