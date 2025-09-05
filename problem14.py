
def collatz(n):
    if n%2 == 0:
        return n//2
    elif n%2 == 1:
        return 3*n +1
def f():

    longest_chain_starter = 0 
    best_starting_number = 0 

    n = 1
    while n<1000000:
        U = n
        len_chainU = 0  
        while U != 1 :
            U = collatz(U)
            len_chainU +=1
        if len_chainU>best_starting_number:
            best_starting_number = len_chainU
            longest_chain_starter = n
        n +=1
    return longest_chain_starter
print(f())