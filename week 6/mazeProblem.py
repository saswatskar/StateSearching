

#a state is a touple (x,y)

class grid : 
    def __init__(self,map,rows,cols) :
        self.map = map
        self.cols = cols
        self.rows=rows


class mazeProblem :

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
            (state[0] , state[1]+1),
            (state[0] , state[1]-1),
            ]
        
        next_states = []

        for person in candidates : 
            if person[1] < self.grid.cols and person[0] < self.grid.rows and self.grid.map[person[0]][person[1]] != 1:
                next_states.append(person)
        

        return next_states


        
def dfs(problem) :
    visited = set()

    def execute(state) :
        if state in visited : 
            return 
        else : 
            visited.add(state)

        if problem.is_goal(state) :
            return [state]
        

        next_states = problem.successors(state)

        for next_state in next_states :
            a = execute(next_state)
            if a != None :
                return [state] + a 
        return None

    
    return execute(problem.start)

'''
first we check the current layer for solutions 
next we check the sublayer for each state in the current layer

first we add all the states in the current layer to cu
'''

def bfs(problem) :

    def shortest_distance(state) :
        
        #queue will store tuples of (state , path to state)

        queue = [(state , [state])]

        visited = set()

        while len(queue) != 0 :
            if queue[0][0] in visited : 
                queue.pop(0)
                continue

            if problem.is_goal(queue[0][0]) :
                return queue[0][1]
            
            next_states = problem.successors(queue[0][0])

            for next_state in next_states : 
                queue.append((next_state , queue[0][1]+[next_state]))
                visited.add(next_state)
            
            queue.pop(0)
        
        return None
    return shortest_distance(problem.start)


        

            

        

        
        






