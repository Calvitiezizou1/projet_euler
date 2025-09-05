
def f(): 
    s = 0 # sum des even number

    u0 = 1 
    u1 = 2 
    u = u1

    while u <= 4000000: 
        
        if u %2 == 0 :
            s += u 
        u = u0 + u1 
        u0 = u1 
        u1 = u 
    return s
print(f()) # retourne 4613732

