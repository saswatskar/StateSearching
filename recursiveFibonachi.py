
def fib(n , fibCache) :
    if n == 1 : 
        return 1 
    if n == 0 :
        return 0 
    print(f"fib({n}) = fib({n-1}) + fib({n-2})")

    return fib(n-1 , fibCache) + fib(n-2 , fibCache)

fib(10)


    



