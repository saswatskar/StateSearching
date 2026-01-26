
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
    memory = []
    def ancestor(a , b) :
        global parents , male , female , spouse 

        if (a,b) in parents : 
            return True 
        
        if a == b :
            return False #a is not ancestor of a
        
        nonlocal memory
        if (a,b) in memory : 
            return False
        else : 
            memory.append((a,b))
        
        
        
        
        for rel in parents : 
            if rel[0] == a : 
                if ancestor(rel[1] , b) == True :
                    return True
        
        
        return False
    return ancestor
ancestor = ancestor_memory()

print(ancestor("biscuit" , "pizza"))

