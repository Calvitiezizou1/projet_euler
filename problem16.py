
def f(n):
    power = str(2**n)
    suma = sum(int(power[i]) for i in range(len(power)))
    return suma

print(f(1000))
