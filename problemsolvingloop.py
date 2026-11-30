# write a program to find a sum of all even numbersup to 50
sum =0
for i in range(1,51):
    if i%2==0:
        sum+=i
print(sum)

# write a program to find a sum of all odd numbers up to 50
sum =0
n=0
while n<=50:
    if n%2!=0:
        sum+=n
    n+=1
print(sum)
# write a program to find a sum of all numbers divisible by 3 up to 50  
sum =0
for i in range(1,51):
    if i%3==0:
        sum+=i
print(sum)