
def fib(n , fibCache) :
    if n == 1 : 
        return 1 
    if n == 0 :
        return 0 
    if n in fibCache : 
        print(f"fib({n}) already exists no need to calculate ")
        return fibCache[n] 
    value = fib(n-1 , fibCache) + fib(n-2 , fibCache)
    if n not in fibCache : 
        fibCache[n] = value
        
    print(f"fib({n}) = fib({n-1}) + fib({n-2})")
    return value 

dict1 = {}
fib(10 , dict1)
print(dict1)

    



