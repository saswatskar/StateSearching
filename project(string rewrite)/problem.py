#problem is all the rules , and end goal to declare a query true or false

from state import state

class problem : 
    
    def __init__(self , rules):
        self.rules = rules

    def is_goal(self , s : state) :
        return False #in the future this may return true based on a fundamental rule check?
    
    def successors(self , s : state) :
        return [] #returns the new states which can be generated upon application of rules
    

'''
[
[0 ,0 , 0] ( 0, 0)
[1 ,1 , 0]
[0 ,0 , 0]
[1 ,1 , 0]
[0 ,0 , 0] ( 4 , 0)
]
'''

class grid : 
    def __init__(self , rows , cols , map) :
        self.map = map
        self.rows = rows
        self.cols = cols
class mazeProblem :
    def __init__(self , grid , start , goal): 
        self.grid = grid
        self.start = start
        self.goal = goal

    def is_goal(self , state : state) :

        if state == self.goal : 
            return True
    
    def successors(self , state : state) :

        next_states = [
            state(self.x+1 , self.y),
            state(self.x-1 , self.y),
            state(self.x , self.y+1),
            state(self.x , self.y-1)
            ]
        
        next_states = list(
            filter(
                lambda x : mazeProblem.grid[x.x][x.y] != 1 , next_states
            )
        )
        next_states = list(
            filter(
                lambda x : x.x <= mazeProblem.grid.cols and x.y <= mazeProblem.grid.rows , next_states
            )
        )

        return next_states
