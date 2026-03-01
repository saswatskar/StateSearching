#problem is all the rules , and end goal to declare a query true or false

from state import state

#problem architecture
class Problem : 
    def get_start(self) :
        raise NotImplementedError

    def is_goal(self , s : state) :
        raise NotImplementedError
    
    def successors(self , s : state) :
        raise NotImplementedError

class Grid : 
    def __init__(self,map,rows,cols) :
        self.map = map
        self.cols = cols
        self.rows=rows

class MazeProblem(Problem) :
    

    def __init__(self , start , goal , grid) :
        self._start = start
        self._goal = goal 
        self._grid = grid 

    def is_goal(self,state) :
        return self._goal == state

    def successors(self , state) :

        candidates = [
            (state[0]+1 , state[1]),
            (state[0]-1 , state[1]),
            (state[0] , state[1]-1),
            (state[0] , state[1]+1),
            
            ]
        
        next_states = []

        for person in candidates : 
            if person[1] < self._grid.cols and person[0] < self._grid.rows  and 0<=person[0] and 0 <= person[1]:
                if  self._grid.map[person[0]][person[1]] != 1:
                    next_states.append(person)
        

        return next_states
    
    def get_start(self) :
        return self._start
    

class NumProblem(Problem) : 
    def __init__(self , start , goal) :
        self._start = start 
        self._goal = goal

    def is_goal(self , state) :
        return state == self._goal 
    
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
    
    def get_start(self) :
        return self._start
            