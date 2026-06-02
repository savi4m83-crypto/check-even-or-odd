# Write a function even_odd(n) that returns whether a number is even or odd.

def even_odd(n):
    if n%2==0:
        print("Even")
    else:
        print("Odd")
number=int(input("Enter the number: "))
even_odd(number)