
def setupFib(func) : 
    fibCache = {}
    def fib(n) :
        print(f"calculating fib({n})")
        nonlocal fibCache
        
        
        if n == 1 : 
            return 1 
        if n == 0 :
            return 0 
        if n in fibCache : 
            print(f"fib({n}) already exists no need to calculate ")
            return fibCache[n] 
        else : 
            print(f"fib({n}) = fib({n-1}) + fib({n-2})")
        value = fib(n-1 ) + fib(n-2)
        if n not in fibCache : 
            fibCache[n] = value
        print(fibCache)
        return value 
    return fib

@setupFib 
def fib(n) :
    pass

print(fib(10))
print(fib(5))
print("/n/n/n/n")
print(fib(8) , "\n")
print(fib(9))





    



