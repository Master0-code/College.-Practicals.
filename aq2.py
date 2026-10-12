#buble sort thing

n = list(map(int, input("Enter numbers with space between them").split()))  
n1 = len(n)

for i in range( n1 - 1):
    for j in range(n1 - i - 1):
        if n[j]> n[j+1]:

            n[j], n[j+1] = n[j+1] , n[j]

print("here is the output",n)