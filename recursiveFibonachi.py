
def fib(n) :
    if n == 1 : 
        return 1 
    if n == 0 :
        return 0 
    print(f"fib({n}) = fib({n-1}) + fib({n-2})")

    return fib(n-1) + fib(n-2)

fib(10)


    



