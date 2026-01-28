#problem is all the rules , and end goal to declare a query true or false

from state import state

class problem : 
    
    def __init__(self , rules):
        self.rules = rules

    def is_goal(self , s : state) :
        return False #in the future this may return true based on a fundamental rule check?
    
    def successors(self , s : state) :
        return [] #returns the new states which can be generated upon application of rules
    


