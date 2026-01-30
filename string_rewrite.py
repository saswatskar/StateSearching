transforms = [
    {"ab" : "ba"},
    {"ab" : "b"},
    {"bb" : "a"},
]

def transform(s , indx , dict_entry) :
    global transforms
    detected_transform = "" + s[indx] + s[indx+1]
    new_string = ""
    for b in range(0,len(s)) : 
        if b==indx : 
            new_string += (transforms[dict_entry])[detected_transform]
            continue
        if b==(indx+1) :
            continue
        new_string+= s[b]
    return new_string



def check_rewrite( x , y ) : #is x transformable into y?
    if x == y :
        return True 
    

s = "abc"
print(transform(s , 0 , 1))
