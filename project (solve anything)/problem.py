#problem is all the rules , and end goal to declare a query true or false

from state import state
'''
problem architecture
class Problem : 
    
    def __init__(self , rules):
        self.rules = rules

    def is_goal(self , s : state) :
        return False #in the future this may return true based on a fundamental rule check?
    
    def successors(self , s : state) :
        return [] #returns the new states which can be generated upon application of rules
'''   
class Grid : 
    def __init__(self,map,rows,cols) :
        self.map = map
        self.cols = cols
        self.rows=rows


class MazeProblem :

    def __init__(self , start , goal , grid) :
        self.start = start
        self.goal = goal 
        self.grid = grid 

    def is_goal(self,state) :
        return self.goal == state

    def successors(self , state) :

        candidates = [
            (state[0]+1 , state[1]),
            (state[0]-1 , state[1]),
            (state[0] , state[1]-1),
            (state[0] , state[1]+1),
            
            ]
        
        next_states = []

        for person in candidates : 
            if person[1] < self.grid.cols and person[0] < self.grid.rows  and 0<=person[0] and 0 <= person[1]:
                if  self.grid.map[person[0]][person[1]] != 1:
                    next_states.append(person)
        

        return next_states
    

class NumProblem : 
    def __init__(self , start , goal) :
        self.start = start 
        self.goal = goal

    def is_goal(self , state) :
        return state == self.goal 
    
    def successors(self , state) :
        candidates = [
            state+1,
            state-1,
            2*state
        ]
        next_states = []

        for i in candidates :
            if -20 <= i and i <= 20 :
                next_states.append(i)
        
        return next_states
            