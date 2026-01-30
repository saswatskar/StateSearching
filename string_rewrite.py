transforms = {
    "ab" : "ba",
    "ab" : "b",
    "bb" : "a",
} 


def check_rewrite( x , y ) : #is x transformable into y?
    if x == y :
        return True 
    
    