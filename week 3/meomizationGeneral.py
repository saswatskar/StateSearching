def memoize_func(func) : 
    cache = {} 

    def wrapper(n) :
        if n in cache : 
            print(f"hit cache for ({n})")
            return cache[n]
        print(f"computing {func.__name__}({n})")
        result = func(n)
        cache[n] = result
        return result
    return wrapper

@memoize_func
def fib(n) :
    print(f"calculating fib({n})")
    if n == 1 : 
        return 1 
    if n == 0 :
        return 0 
    print(f"fib({n}) = fib({n-1}) + fib({n-2})")
    return fib(n-1) + fib(n-2)


while True : 
    try :
        print(fib(int(input("enter fib to calculate(-1 to exit)"))))

    except ValueError : 
        break


