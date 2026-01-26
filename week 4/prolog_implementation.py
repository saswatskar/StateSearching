
#relationship tuples : 
parents = [
    ("biscuit", "geetarani"),
    ("geetarani", "hara"),
    ("hara", "saswat"),
    ("saswat", "pizza"),
    ("saswat", "chocolate"),
    ("kofta", "rashmi"),
    ("rashmi", "cookie"),
    ("veena", "himanya"),
    ("himanya", "chicken")
]
male = ("hara", "biscuit", "saswat", "chocolate")
female = ("geetarani", "pizza", "cookie", "rashmi", "kofta", "veena", "himanya", "chicken")
spouse = [
    ("rashmi", "hara"),
    ("hara", "rashmi"),
    ("himanya", "saswat"),
    ("saswat", "himanya")
]


'''
ancestor(A,B)
check if B is child of A ( if a touple like (A,B) exists)
check if ancestor(C,B) is true for any C is child of A {recursive}
'''

def ancestor_memory() :
    memory_false = []
    memory_true = []
    def ancestor(a , b) :
        global parents , male , female , spouse 
        nonlocal memory_false , memory_true

        if (a,b) in memory_false : 
            return False
        if (a,b) in memory_true : 
            return True 
        
        if (a,b) in parents : 
            memory_true.append((a,b))
            return True 
        
        if a == b :
            memory_false.append((a,b))
            return False #a is not ancestor of a
        
        
        
        
        
        
        
        for rel in parents : 
            if rel[0] == a : 
                if ancestor(rel[1] , b) == True :
                    memory_true.append((a,b))
                    return True
        
        memory_false.append((a,b))
        
        return False
    return ancestor
ancestor = ancestor_memory()

print(ancestor("biscuit" , "pizza"))

