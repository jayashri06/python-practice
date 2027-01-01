n = int(input("Enter a number:"))

rev = 0
temp = n

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10
if rev == n:
    print("The number is palindrome")
else:
    print("The number is not palindrome")