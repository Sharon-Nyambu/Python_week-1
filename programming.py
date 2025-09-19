def sum_natural_numbers(n):
    return n * (n + 1) // 2
#Example 
print(sum_natural_numbers(10)) #output: 55
                                                                                             
   
   
   #2.Factorial of a number  
def factorial(n):
    if n == 0 or n ==1:
      return 1
    else:
        return n * factorial(n - 1)
print(factorial(5))




    
# 4. Multiplication Table
def multiplication_table(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

print("\nMultiplication Table of 3:")
multiplication_table(3)


# 5. Prime Number Checker
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

print("\nIs 29 prime?", is_prime(29))


# 6. Greatest of Three Numbers
def greatest_of_three(a, b, c):
    return max(a, b, c)

print("Greatest among (12, 7, 25):", greatest_of_three(12, 7, 25))


# 7. Reverse a Number
def reverse_number(n):
    return int(str(n)[::-1])

print("Reverse of 1234:", reverse_number(1234))


# 8. Fibonacci Sequence
def fibonacci(n):
    sequence = []
    a, b = 0, 1
    for _ in range(n): 
        sequence.append(a)
        a, b = b, a + b
    return sequence

print("First 7 Fibonacci numbers:", fibonacci(7))


# 9. Armstrong Number
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d)**power for d in digits)
    return total == n

print("Is 153 an Armstrong number?", is_armstrong(153))
print("Is 123 an Armstrong number?", is_armstrong(123))


# 10. Simple Calculator
def calculator(a, b, operator):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Invalid operator"

print("5 + 3 =", calculator(5, 3, '+'))
print("10 - 4 =", calculator(10, 4, '-'))
print("6 * 7 =", calculator(6, 7, '*'))
print("20 / 5 =", calculator(20, 5, '/'))


# 3. Even or Odd
def even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

print("2 is:", even_odd(2))








