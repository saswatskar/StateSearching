📘 Project Documentation — Search Framework

You can paste this into a README.md and evolve it.

Search Framework — Uninformed Search Architecture
Overview

This project implements a modular uninformed search framework with strict abstraction boundaries.

The architecture separates:

Problem definition (domain rules)

Solver strategy (search algorithm)

Supporting structures (e.g., Grid)

The goal is to ensure that:

New problems can be added without modifying solvers.

New solvers can be added without modifying problems.

Internal representations do not leak across boundaries.

Core Architecture
1. Problem Interface

All search problems must implement the following contract:

class Problem:
    def get_start(self):
        raise NotImplementedError

    def is_goal(self, state):
        raise NotImplementedError

    def successors(self, state):
        raise NotImplementedError
Responsibilities

A Problem defines:

The structure of a state

The initial state

The goal condition

How successor states are generated

A Problem does NOT:

Perform search

Track visited states

Store solver artifacts

Expose internal representation unnecessarily

2. Solver Interface

All solvers inherit from:

class Solver:
    def solve(self, problem):
        raise NotImplementedError
Responsibilities

A Solver:

Implements a search strategy

Interacts ONLY through the Problem interface

Never accesses internal attributes directly

Never modifies problem state

This ensures strict decoupling.

Implemented Solvers
DFSsolver

Recursive depth-first search

Uses global visited set

Returns path if found

Does not guarantee shortest path

BFSsolver

Iterative breadth-first search

Uses queue + visited set

Guarantees shortest path (in unweighted graph)

BFSsolver_2

BFS with parent-pointer reconstruction

More memory efficient path tracking

DLSsolver

Depth-Limited Search

Uses cutoff semantics

Prevents infinite depth recursion

IDSsolver

Iterative Deepening Search

Repeatedly applies DLS with increasing depth

Combines DFS memory efficiency with BFS completeness

Implemented Problems
MazeProblem

Represents a 2D grid-based navigation problem.

Depends on:

Grid.in_bounds(state)
Grid.is_valid(state)

MazeProblem does NOT inspect grid representation directly.

Encapsulation boundary:

Solver → Problem → Grid

Grid owns spatial invariants.

NumProblem

State space over integers with transitions:

+1

-1

*2

Demonstrates that solvers are domain-independent.

Design Principles Enforced
1. Interface Discipline

Solvers depend only on:

get_start()

is_goal()

successors()

2. Encapsulation

Internal fields use _private convention.

3. Minimal Exposure

Goal and grid internals are not exposed.

4. Representation Independence

MazeProblem does not depend on Grid’s storage format.

5. Directional Dependency

Solver
↓
Problem
↓
Supporting structures

No upward knowledge.

Current Strengths

Clear abstraction boundary

Strategy-pattern-like solver design

Domain-independent algorithms

Multi-problem compatibility

Future Extensions (Planned)

Add new Problem type (e.g., Word Ladder)

Add RandomWalkSolver

Introduce heuristic-based solver (A*)







week 7 day 3 :

    #we shall implement wordLadderProblem  
        we cant touch solver , if we touch solver there is some contract and abstracion leaks
        dictionary is a set to introduce o(1) search time , since each item is unique
        for the new problem.