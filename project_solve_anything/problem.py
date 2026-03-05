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
        self._map = map
        self._cols = cols
        self._rows=rows
    
    def in_bounds(self , state) :
        if state[0] >= 0 and state[1] >= 0 :
            if state[0] < self._rows and state[1] < self._cols  :
                return True
        
        return False

    def is_valid(self,state) :

        if self._map[state[0]][state[1]] == 1 :
            return False
        
        return True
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
            if self._grid.in_bounds(person) and self._grid.is_valid(person) :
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
            

class WordLadderProblem(Problem) :
    
    def __init__(self , start , goal , dictionary) :
            #dict is set
        self._start = start
        self._goal = goal
        self._dict = dictionary

        if len(start) != len(goal) :
            raise ValueError("len(start) should be equal to len(goal)")

    
    def is_goal(self , state) :
        return state == self._goal
    
    def get_start(self) :
        return self._start
    
    def successors(self, state):

        alphabets = "abcdefghijklmnopqrstuvwxyz"
        next_states = []

        for i in range(len(state)):
            for letter in alphabets:

                if letter == state[i]:
                    continue

                candidate = state[:i] + letter + state[i+1:]

                if candidate in self._dict:
                    next_states.append(candidate)

        return next_states    
        


                









