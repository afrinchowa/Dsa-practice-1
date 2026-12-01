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

# write a program to create a billing system for a shop
total = 0
while True:
    item_price = input("Enter the price of the item (or type 'done' to finish): ")
    if item_price.lower() == 'done':
        break
    try:
        total += float(item_price)
    except ValueError:
        print("Please enter a valid number.")
print(f"Total bill: ${total:.2f}")

# write a program to check how many times alphabet "o" appears in a given string
input_string = input("Enter a string: ")
count = 0
for char in input_string:
    if char.lower() == 'o':
        count += 1
print(f"The letter 'o' appears {count} times in the given string.")

    # write a program to convert the following string into a list
input_string = "apple, banana, cherry, date"
fruits = input_string.split(", ")
print(fruits)

# write a program to find the factorial of a given number
num = int(input("Enter a number to find its factorial: "))