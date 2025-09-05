
def f(): 
    s = 0 # sum des even number

    n =0 

    while n  <= 639000: 
        ns = n*n
        if  ns% 2 == 1 : 
            s+= ns
        n+=1 
        print(ns)
    return s
print(f()) # retourne 4613732

