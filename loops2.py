# 41. Check if a number is palindrome using loop.
def fun(n):
    rev=0
    temp=n
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp=temp//10
    if rev==n:
        return "palindrome"
    else:
        return "not palindrome"
n=int(input("enter a number:"))
print(fun(n))

# 42. Print multiplication tables from 1 to 10.
def fun(n):
    for i in range(1,n+1):
        for j in range(1,11):
            print(i,"*",j,"=",i*j)
n=int(input("enter a number:"))
fun(n)

# 43. Display the sum of factorials from 1 to 5.
def fun(n):
    sum=0
    for i in range(1,n+1):
        fact=1
        for j in range(1,i+1):
            fact=fact*j
        sum+=fact
    return sum
n=int(input("enter a number:"))
print(fun(n))

# 44. Check if a number is perfect number using loop.
def fun(n):
    sum=0
    for i in range(1,n):
        if n%i==0:
            sum+=i
    if sum==n:
        return "perfect number"
    else:
        return "not perfect number"
n=int(input("enter a number:"))
print(fun(n))

# 45. Print all factors of a number.
def fun(n):
    for i in range(1,n):
        if n%i==0:
            print(i)
n=int(input("enter a number:"))
fun(n)

# 46. Find HCF of two numbers.
def fun(a,b):
    while b!=0:
        a,b=b,a%b
    return a
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print(fun(a,b))

# 47. Find the count of digits divisible by 3
def fun(n):
    count=0
    for i in range(1,n+1):
        if i%3==0:
            count+=1
    return count
n=int(input("enter a number:"))
print(fun(n))

# 48. Count the number of trailing zeroes in a factorial
def fun(n):
    count=0
    while n>=5:
        n=n//5
        count+=n
    return count
n=int(input("enter a number:"))
print(fun(n))

# 49. Print pattern: 1, 12, 123, ... up to n lines.
def fun(n):
    for i in range(1,n+1):
        res=""
        for j in range(1,i+1):
            res+=str(j)+" "
        print(res)
n=int(input("enter a number:"))
fun(n)

# 50. Sum of alternate numbers up to 20.
def fun(n):
    sum=0
    for i in range(1,21,2):
        sum+=i
    return sum
n=int(input("enter a number:"))
print(fun(n))

# 51. Count and sum only even numbers from 1–50.
def fun(n):
    count=0
    sum=0
    for i in range(1,n+1):
        if i%2==0:
            count+=1
            sum+=i
    print(count)
    print(sum)
n=int(input("enter a number:"))
fun(n)

# 52. Count and sum only odd numbers from 1–50.
def fun(n):
    count=0
    sum=0
    for i in range(1,n+1):
        if i%2!=0:
            count+=1
            sum+=i
    print(count)
    print(sum)
n=int(input("enter a number:"))
fun(n)

# 53. Find difference between sum of even and odd digits.
def fun(n):
    e=0
    o=0
    for i in range(1,n+1):
        if i%2==0:
            e+=i
        else:
            o+=i
    return e-i
n=int(input("enter a number:"))
print(fun(n))

# 54. Print diamond pattern of stars.
def fun(n):
    for i in range(1,n+1):
        res=""
        for space in range(1,n-i+1):
            res+=" "
        for j in range(1,i+1):
            res+="*"+" "
        print(res)
n=int(input("enter a number:"))
fun(n)

# 55. Generate first n numbers in Fibonacci series.
def fun(n):
    a,b=0,1
    for i in range(1,n+1):
        print(a)
        a,b=b,a+b
n=int(input("enter a number:"))
fun(n)

# 56.Display square number pattern.
def fun(n):
    for i in range(1,n+1):
        res=""
        for j in range(1,n+1):
            res+="*"+" "
        print(res)
n=int(input("enter a number:"))
fun(n)

# 57. Display hollow square pattern using stars.
def fun(n):
    for i in range(1,n+1):
        res=""
        for j in range(1,n+1):
            if i==1 or i==n or j==1 or j==n:
                res+="*"+" "
            else:
                res+=" "+" "
        print(res)
n=int(input("enter a number:"))
fun(n)

# 58. Display pattern: 1, 4, 9, 16... (n terms).
def fun(n):
    for i in range(1,n+1):
        res=i*i
        print(res)
n=int(input("enter a number:"))
fun(n)

# 59. Find number of terms required to exceed sum > 1000.
def fun():
    s=0
    i=0
    while True:
        s+=i
        if s>1000:
            return i
        i+=1
print(fun())

# 60. Print numbers using nested loop (table format).
def fun(n):
    for i in range(1,n+1):
        for j in range(1,11):
            print(i,"*",j,"=",i*j)
n=int(input("enter a number:"))
fun(n)

# 71. Print pattern: A B C, D E F
def fun(n):
    A=65
    res=""
    for i in range(1,n+1):
        res+=chr(A)+" "
        A+=1
    return res
n=int(input("enter a number:"))
print(fun(n))

# 72. Create number pyramid using loop
def fun(n):
    for i in range(1,n+1):
        res=""
        for j in range(1,i+1):
            res+=str(j)
        print(res)
n=int(input("enter a number:"))
fun(n)

# 73. Count digits without converting to string.
def fun(n):
    c=0
    while n>0:
        digit=n%10
        c+=1
        n=n//10
    return c
n=int(input("enter a number:"))
print(fun(n))

# 74. Check for harshad number using loop.
def fun(n):
    s=0
    temp=n
    while temp>0:
        digit=temp%10
        s+=digit
        temp=temp//10
    if n%s==0:
        return "True"
    else:
        return "False"
n=int(input("enter a number:"))
print(fun(n))

# 75. Find magic number using loop.
def fun(n):
    while n>9:
        s=0
        for i in str(n):
            s+=int(i)
        n=s
    if n==1:
        return "Magic"
    else:
        return "Not Magic"
n=int(input("enter a number:"))
print(fun(n))
# 
# 76.Check if number is automorphic using loop.
def fun(n):
    square = n * n
    temp = n
    while temp > 0:
        if temp % 10 != square % 10:
            return False
        temp //= 10
        square //= 10
    return True
n=int(input("enter a number:"))
print(fun(n))

# 77. Create a calculator with loop-based menu.
def calculator(a, b, choice):
    if choice == 1:
        print("Addition:", a + b)
    elif choice == 2:
        print("Subtraction:", a - b)
    elif choice == 3:
        print("Multiplication:", a * b)
    elif choice == 4:
        print("Integer Division:", a // b)
    elif choice == 5:
        print("Modulus:", a % b)
    else:
        print("Invalid choice!")

# Input values
a = int(input("Enter a value: "))
b = int(input("Enter b value: "))

# Display menu
print("\nChoose an operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Integer Division")
print("5. Modulus")

# User choice
choice = int(input("Enter your choice (1-5): "))

# Call the calculator function
calculator(a, b, choice)

# 78. Find digital root using loop.
def digital_root(n):
    while n > 9:
        sum_digits = 0
        while n > 0:
            sum_digits += n % 10
            n //= 10
        n = sum_digits
    return n
num = int(input("Enter a number: "))
print( digital_root(num))

# 79. Find prime factors of a number using loop.
def fun(n):
    i = 2
    while n > 1:
        if n % i == 0:
            print(i, end=" ")
            n //= i
        else:
            i += 1
n = int(input("Enter a number: "))
fun(n)

# 80. Convert decimal to binary using loop
def fun(n):
    binary = ""
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary 
        n //= 2
    return binary or "0" 
num = int(input("Enter a decimal number: "))
print(fun(num))
