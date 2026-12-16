#checking is a number is the power of 2 or no

input('n & (n-1) == 0, means  binary of the diffrence with one number and the same number substraccted by one. Press Enter')
print('Checking if a number is the power of 2 or not')
n = int(input('enter a number which you think is a power of 2'))
guess = input(' are you sure its a power of 2????????????')
if n & (n-1) == 0:
    print(n, 'is a power of 2           your guess:     ', guess)
else:
    print(n, 'is not power of 2           your guess:     ', guess)


# checking if a number is the power of 4 or no
input('to check if a number is the power of 4 we have t first do the formula " n % 3 == 1". PRess Enter     ')
k = int(input('enter a number which you think is a power of 4'))
gues = input(' are you sure its a power of 4????????????')
if k % 3  == 1:
    print(n, 'is a power of 4           your guess:     ', gues)
else:
    print(n, 'is not power of 4           your guess:     ', gues)


# checking if a number is the power of 8
input('to check if a number is the power of 8 we have t first do the formula " n % 7  == 1". PRess Enter     ')
d = int(input('enter a number which you think is a power of 8'))
gue = input(' are you sure its a power of 8????????????')
if d % 3  == 7:
    print(n, 'is a power of 8           your guess:     ', gue)
else:
    print(n, 'is not power of 8           your guess:     ', gue)


# binary exponentiation
input("Binary exponentiation uses bits of the exponent.  Press Enter ")
print("  2^8 = 256   exponent 8 = binary", bin(8)[2:])
print("  2^5 = 32    exponent 5 = binary", bin(5)[2:])

exp = int(input("Enter exponent (try 3 or 6): "))
print("  exponent", exp, "= binary", bin(exp)[2:])
input("Binary exponentiation reads bits of exponent.  Press Enter ")
print("  2^", exp, "=", 2**exp)