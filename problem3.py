#The prime factors of  are  and .
# What is the largest prime factor of the number ?


def largestPfator(N):
    d = 2 
    while d*d <=N:
        if N%d == 0:
            N//=d 
        else :
            d+=1
    return N

print(largestPfator(600851475143))

