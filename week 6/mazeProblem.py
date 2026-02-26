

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
            (state[0] , state[1]-1),
            (state[0] , state[1]+1),
            
            ]
        
        next_states = []

        for person in candidates : 
            if person[1] < self.grid.cols and person[0] < self.grid.rows and self.grid.map[person[0]][person[1]] != 1:
                if 0<=person[0] and 0 <= person[1] :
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


def bfs(problem):
    from collections import deque
    queue = deque()
    queue.append((problem.start, [problem.start]))

    visited = set()
    visited.add(problem.start)

    while queue:
        state, path = queue.popleft()

        if problem.is_goal(state):
            return path

        for next_state in problem.successors(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [next_state]))

    return None

def bfs2(problem) :
    from collections import deque
    queue = deque()
    parents = {}
    queue.append(problem.start,)

    visited = set()
    visited.add(problem.start)

    while queue:
        state = queue.popleft()

        if problem.is_goal(state):
            path = []
            q = state
            while q in parents :
                path.append(q)
                q = parents[q]
            path.append(q)

            path.reverse()
            return path

        for next_state in problem.successors(state):
            if next_state not in visited:
                parents[next_state] = state
                visited.add(next_state)
                queue.append(next_state)

    return None



grid1_map = [
    [0,0,0],
    [0,0,0],
    [0,0,0]
]


grid1 = grid(grid1_map, 3, 3)
start1 = (0,0)
goal1 = (2,2)

grid2_map = [
    [0,0,1],
    [0,0,0],
    [0,0,0]
]

grid2 = grid(grid2_map, 3, 3)
start2 = (0,0)
goal2 = (2,2)

grid3_map = [
    [0,1,0],
    [0,1,0],
    [0,0,0]
]

grid3 = grid(grid3_map, 3, 3)
start3 = (0,0)
goal3 = (2,2)

grid5_map = [
    [0,0,0,0,1],
    [1,1,0,1,0],
    [0,0,0,1,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
]

grid5 = grid(grid5_map, 5, 5)
start5 = (0,0)
goal5 = (4,4)



print(dfs(mazeProblem(start1 , goal1 , grid1)))
print(bfs(mazeProblem(start1 , goal1 , grid1)))
print(dfs(mazeProblem(start2 , goal2 , grid2)))
print(bfs(mazeProblem(start2 , goal2 , grid2)))
print(dfs(mazeProblem(start3 , goal3 , grid3)))
print(bfs(mazeProblem(start3 , goal3 , grid3)))
print(dfs(mazeProblem(start5 , goal5 , grid5)))
print(bfs(mazeProblem(start5 , goal5 , grid5)))
print("\n\n\n\n")
print(bfs2(mazeProblem(start1 , goal1 , grid1)))
print(bfs2(mazeProblem(start2 , goal2 , grid2)))
print(bfs2(mazeProblem(start3 , goal3 , grid3)))
print(bfs2(mazeProblem(start5 , goal5 , grid5)))

        

            

        

        
        






