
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

grid5 = problem.Grid(grid5_map, 5, 5)
start5 = (0,0)
goal5 = (4,4)

problem1 = problem.MazeProblem( start5 , goal5 , grid5 )

print(solver1.solve(problem1))



solver_number = solver.DFSsolver()
problem_number = problem.NumProblem(2 , 9)

print(solver_number.solve(problem_number))

solver_number_2 = solver.DLSsolver(20)

print(solver_number_2.solve(problem_number))

solver_ids = solver.IDSsolver()
solver_BFS = solver.BFSsolver_2()
print(solver_ids.solve(problem_number))
print(solver_BFS.solve(problem_number))


dictionary = {
    "cold","cord","card","ward","warm","word"
}
problem7 = problem.WordLadderProblem("cold" , "warm" , dictionary)

print(solver_BFS.solve(problem7))

randomsolver = solver.RandomWalkSolver()

print(randomsolver.solve(problem7))
print(randomsolver.solve(problem_number))