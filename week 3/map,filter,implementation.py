def my_map(func , X) :
    L = []
    for indx in range(0,len(X)) : 
         L.append(func(X[indx])) 
    return L

def my_filter(bool_expression , X) :
    L = []
    for item in X : 
        if bool_expression(item) :
            L.append(item)
    return L 


square = lambda x : x*x

testlist = [4 , 5 , 7 , 2 , 9] 

print(my_map(square , testlist))
print(testlist)

testlist = [4 , 5 , 7 , 2 , 9] 
even_predicate = lambda x : x%2 == 0

print(my_filter(even_predicate , testlist))
print(testlist)

y = list(filter(
     lambda x : x%2 == 0 ,  testlist
))

print(y)
print(testlist)