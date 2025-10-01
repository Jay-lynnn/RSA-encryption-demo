# RSA Encryption Demo
# -------------------
# Author: Jesslyn (GitHub: Jay-lynnn)
# Description:
#   A simple implementation of RSA encryption in Python.
#   - Asks the user to enter two prime numbers
#   - Generates keys (n, e, d)
#   - Encrypts and decrypts text messages (per byte)
# Note: This is for educational purposes only, not secure for real-world use.


import math

while True: 
    jawaban_p = int(input("Pick your first prime number: "))
    if jawaban_p <= 1:
        print("This isn't even possible to be a prime number, AGAIN!")
        continue
    is_prime = True
    limit = int(math.sqrt(jawaban_p))
    for i in range(2, limit + 1):
        if jawaban_p % i == 0:
            is_prime = False
            break
    if is_prime:
        break
    else:
        print("Not prime. Please choose something else.")


while True: 
    jawaban_q = int(input("Pick your second prime number: "))
    if jawaban_q <= 1:
        print("This isn't even possible to be a prime number, AGAIN!")
        continue
    is_prime = True
    limit = int(math.sqrt(jawaban_q))
    for i in range(2, limit + 1):
        if jawaban_q % i == 0:
            is_prime = False
            break
    if is_prime:
        break
    else:
        print("Not prime. Please choose something else.")

phi_n = (jawaban_p - 1) * (jawaban_q - 1)

def gcd (a,b): 
    while b!=0: 
        a, b = b, a % b 
    return a 


a = None

for candidate in range(3, phi_n, 2):
    g= gcd(candidate, phi_n)
    if g==1:
        a = candidate
        break

e = a
if e is None:
    print("No valid e found")
    raise SystemExit
    
print("Chosen e: ", e)
print("Check gcd(e, phi_n):", gcd(e, phi_n))

d = pow(e, -1, phi_n)
print("Chosen d:", d)
print("check (e x d) % phi_n:", (e*d) % phi_n)

print("-------------------------------------------------")
n = jawaban_p * jawaban_q
print("n =", n)

#m = int(input("Your message: "))
#if m <= 0 or m >= n:
#    print("Pick a positive number < n.")
#    raise SystemExit

#C  = pow(m, e, n)
#m2 = pow(C, d, n)

#print("C (ciphertext) =", C)
#print("Decrypted m2   =", m2)
#print("Roundtrip ok?  ", m2 == m)

msg = input("Your secret chat: ") 
b = msg.encode("utf-8") 

#Encrypt each byte
c_list = [pow(x, e, n) for x in b]
print("Encrypted (ciphertext) =", c_list)

#Decrypt each byte
m_list = [pow(c, d, n) for c in c_list]
b2 = bytes(m_list)
msg2 = b2.decode("utf-8", errors="ignore")
print("Decrypted text =", msg2)

#Roundtrip check
print("Roundtrip ok? ", msg2 == msg)

