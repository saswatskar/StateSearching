def make_counter() :
    count = 0 
    def increase_count() : 
        nonlocal count 
        count+=1 
        return count
    return increase_count

x = make_counter() 
print(x())
print(x())
print(x())
print(x())