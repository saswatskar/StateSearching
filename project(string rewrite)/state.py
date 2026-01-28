# here a state is defined by the string , the current string which is asked to match is a state
#a state is purely a string and no other data is stored in it

class state :
    def __init__(self , name):
        self.name = name
    
    def __eq__(self, value):
        if not isinstance(value , self) :
            return NotImplemented
        else :
            return self.name == value.name
    def __hash__(self):
        return hash(self.name)


s1 = state("a")
s2 = state("a")

print(s1 == s2)