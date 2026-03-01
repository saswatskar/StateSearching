# here a state is defined by the string , the current string which is asked to match is a state
#a state is purely a string and no other data is stored in it

class state :
    def __init__(self , x , y):
        self.x = x
        self.y = y
    
    def __eq__(self, value):
        if not isinstance(value , state) :
            return NotImplemented
        else :
            return (self.x == value.x) and (self.y==value.y)
    def __hash__(self):
        return hash((self.x , self.y))