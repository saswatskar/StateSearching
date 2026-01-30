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
    
    #generation of future states
    next_states = [] 
    for i in range(0 , len(x)) :
        if x[i] == "a" and x[i+1] == "b" : 
            
            next_states.append(transform(x , i , 0))
            next_states.append(transform(x , i , 1))
        
        elif x[i] == "b" and x[i+1] == "b" :

            next_states.append(transform(x , i , 2))
        

    

s = "abc"
print(transform(s , 0 , 1))
