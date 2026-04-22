#solver is going to procedurally apply the rules to prove or disprove states or 
# break them down into further states and try to prove them
class Solver : 
    def solve(self , problem) :
        raise NotImplementedError("sublcasses must implement solve()")

class DFSsolver(Solver) :
    
    def solve(self ,problem) :
        visited = set()

        def execute(state) :
            if state in visited : 
                return None
            else : 
                visited.add(state)

            if problem.is_goal(state) :
                return [state]
            

            next_states = problem.successors(state)

            for next_state in next_states :
                a = execute(next_state)
                if a is not None :
                    return [state] + a 
            return None

        
        return execute(problem.get_start())
    
class BFSsolver(Solver) :
    

    def solve(self ,problem):
        from collections import deque
        queue = deque()
        a = problem.get_start()
        queue.append((a, [a]))

        visited = set()
        visited.add(a)

        while queue:
            state, path = queue.popleft()

            if problem.is_goal(state):
                return path

            for next_state in problem.successors(state):
                if next_state not in visited:
                    visited.add(next_state)
                    queue.append((next_state, path + [next_state]))

        return None

class BFSsolver_2(Solver) :
    def solve(self , problem) :
        from collections import deque
        queue = deque()
        parents = {}
        a = problem.get_start()
        queue.append(a)

        visited = set()
        visited.add(a)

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
    
class DLSsolver(Solver) :
    def __init__(self , limit) :
        self.limit = limit

    def solve(self , problem) :

        def execute(state , depth,path_set) :

            if problem.is_goal(state) :
                return [state]
            
            if depth == self.limit :
                return "cutoff"

            if state in path_set : 
                return None

            path_set.add(state)

            next_states = problem.successors(state) 

            depthlimit_reached = False
            for next_state in next_states : 
                a = execute(next_state , depth+1 , path_set)
                if type(a) == list :
                    return [state] + a
                
                if a == "cutoff" :
                    depthlimit_reached =True
            
            path_set.remove(state)
            
            if depthlimit_reached :
                return "cutoff"
            
            return None
            
        return execute(problem.get_start() , 0 , set())
    
class IDSsolver(Solver) :
    def solve(self , problem) :
        depth = 0
        
        while True : 

            cheating = DLSsolver(depth)
            a = cheating.solve(problem)

            if isinstance(a , list) :
                print(f"found list at {depth} ")
                return a
            
            if a is None : 
                return None
            
            #if a is cutoff
            depth+=1



            
class RandomWalkSolver(Solver) :

    def __init__(self , max_steps = 1000) :
        self._max_steps = max_steps

    def solve(self , problem) :
        import random
        state = problem.get_start()

        path = [state]

        for step in  range(0,self._max_steps) :

            if problem.is_goal(state) :
                return path
            
            sucks = problem.successors(state) 

            if len(sucks) == 0 :
                return None

            successor = random.choice(sucks)

            state = successor
            path.append(state)
        
        return None

        





