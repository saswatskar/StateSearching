transforms = [
    {"ab" : "ba"},
    {"ab" : "b"},
    {"bb" : "a"},
]

visited = []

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
    print(f"currently checking {x}")
    global visited
    if x == y :
        return True 
    
    #avoidance of loops (no memoization)
    if (x , y) in visited : 
        print("this state is already seen before , i will not enter into its computation")
        return
    else : 
        visited.append((x,y))

    
    #generation of future states
    next_states = [] 
    for i in range(0 , len(x)-1) :
        if x[i] == "a" and x[i+1] == "b" : 
            a1temp = transform(x , i , 0)
            b1temp = transform(x , i , 1)
            next_states.append(a1temp)
            next_states.append(b1temp)
            print(f"'{x}' -> '{a1temp}' &'{x}' -> '{b1temp}' ")
        
        elif x[i] == "b" and x[i+1] == "b" :
            c1temp = transform(x , i , 2)
            next_states.append(c1temp)
            print(f"'{x}' -> '{c1temp}'")

    print(f"now we will check " , next_states)
    #if there are no next states then false
    if len(next_states) == 0 :
        print("no more transformations")
        return False
    else : 
        for next_time in next_states : 
            if check_rewrite(next_time , y) :
                return True
        return False

    

s = "abc"
print(transform(s , 0 , 1))

print(check_rewrite("abbbab" , "aaa"))
