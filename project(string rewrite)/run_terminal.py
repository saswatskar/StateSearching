
import problem
import solver

solver1 = solver.DFSsolver()

grid5_map = [
    [0,0,0,0,1],
    [1,1,0,1,0],
    [0,0,0,1,0],
    [0,1,1,1,0],
    [0,0,0,0,0]
]

grid5 = problem.grid(grid5_map, 5, 5)
start5 = (0,0)
goal5 = (4,4)

problem1 = problem.mazeProblem( start5 , goal5 , grid5 )

print(solver1.solve(problem1))