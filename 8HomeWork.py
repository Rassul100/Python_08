#Первое задание
numbers = [2,2,3]

result = 1

for i in range(len(numbers)):
    result = result * numbers[i]

print("Результат", result)

#Второе задание
a = [2, 2, 3]
b = []  

for i in a:
    
    if i not in b:
        b.append(i)

print(b)