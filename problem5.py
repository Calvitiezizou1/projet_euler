

#What is the smallest positive number that is evenly divisible by all of the numbers from  1to20 ?

def f(): 
    m = True
    a = 10 
    while m :
        a+=1
        for i in range(1,21):
            if a%i == 0 :
                m = False
            else : 
                m = True
                break
                
        
    return a
