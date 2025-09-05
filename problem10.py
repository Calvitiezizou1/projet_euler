# Find the sum of all the primes below two million.

import problem7 # pour la fonton isPrime 
def sumation(twomillion):
    s = 0 
    for i in range(2,twomillion):
        if problem7.isPrime(i) :
            s+= i
    return s

print(sumation(2000000))
