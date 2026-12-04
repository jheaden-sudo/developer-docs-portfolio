# AI Sudoku Solver

**Version 1.1 — Technical and Editorial Revision (December 2026)**

## Project Overview

This project explores the conceptual design of an artificial
intelligence agent that solves Sudoku puzzles through constraint
propagation, heuristic search, and backtracking.

Originally developed in 2016, this project examines how human
problem-solving strategies can be translated into an algorithm.

The project explores:

- Constraint satisfaction problems
- Candidate elimination
- State-space representation
- Computational complexity
- Heuristic search
- Backtracking
- Algorithm design through pseudocode

This is a conceptual design rather than a tested software
implementation.

## Sudoku Terminology

A standard Sudoku puzzle consists of a 9 × 9 grid divided
into nine 3 × 3 boxes.

| Term | Definition |
| --- | --- |
| Square | An individual cell containing a digit or a set of possible digits. |
| Row | A horizontal collection of nine squares. |
| Column | A vertical collection of nine squares. |
| Box | A 3 × 3 collection of nine squares. |
| Unit | Any row, column, or box. |
| Candidate | A digit that remains a possible value for an unsolved square. |
| Peer | Another square sharing a row, column, or box with a given square. |
| Given | A digit supplied in the original puzzle. |

A valid completed puzzle contains each digit from 1 through 9
exactly once in every row, column, and box.

## The Grid of Potential

In my original 2016 design, I referred to the collection
of possible values for each square as the **Grid of Potential**.

This concept remains central to the revised algorithm.

Each unsolved square initially contains a collection of
candidate digits:

```text
[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

As the algorithm examines the solved squares in each
row, column, and box, it eliminates candidates that
would violate the rules of Sudoku.

For example, if the digits 1, 3, 5, 7, and 9 already
occur among a square's peers, its remaining candidates
are:

```text
[2, 4, 6, 8]
```

As additional squares are solved, the collection of
possible values becomes smaller.

When only one candidate remains, the square can be
assigned that value.

This technique is commonly described as **constraint
propagation**.

The original design described this process as brute-force
search. However, eliminating invalid candidates through
known constraints is different from exhaustively testing
every possible assignment.

## State-Space Representation

The original design described each square as a vertex
in a state traversal tree.

This revision distinguishes between two related
representations.

### Constraint Graph

In a constraint graph:

- Each vertex represents a square.
- Each vertex has a domain of possible values.
- An edge represents a constraint between two squares.
- Connected squares cannot contain the same digit.

Every square in a standard Sudoku puzzle has 20
distinct peers.

The graph represents the relationships between squares
that determine which candidate values are permissible.

### Search Tree

In a search tree:

- Each node represents a possible state of the puzzle.
- Each branch represents a candidate assignment.
- A terminal node may represent a complete solution
  or an unsuccessful branch.

The search tree represents the different configurations
the puzzle can occupy as the algorithm progresses.

Distinguishing these representations makes it possible
to describe constraint propagation separately from
the exploration of alternative solutions.

## Human-Inspired Problem Solving

In my original academic work, I described my own
approach to solving Sudoku puzzles:

> This is how I approach Sudoku games when I have the
> luxury of being a human who can scan the contents of
> the board as a whole. I look for the “easy ones” and
> solve those first.

This observation provides the foundation for the
revised search strategy.

Rather than selecting an arbitrary unsolved square,
the algorithm prioritizes squares that have the
fewest remaining candidates.

A square with only one candidate can be solved
without making a speculative assignment.

If no such square exists, selecting the square with
the fewest candidates reduces the number of
alternatives that must be explored immediately.

This selection strategy is known as the **minimum
remaining values (MRV) heuristic**.

## Heuristic Search and Backtracking

A heuristic guides the selection of the next action
without necessarily guaranteeing that the selected
action is the best possible choice.

The original design expressed concern that heuristic
search might be inappropriate for a puzzle requiring
a unique solution.

However, a heuristic can guide the order in which
possible solutions are explored without sacrificing
correctness when combined with complete backtracking.

The revised algorithm uses three complementary
techniques.

| Technique | Purpose |
| --- | --- |
| Constraint propagation | Eliminate candidates that violate Sudoku rules. |
| Minimum remaining values | Prioritize squares with the fewest candidates. |
| Backtracking | Reverse unsuccessful assignments and explore alternatives. |

If constraint propagation cannot solve another
square, the algorithm selects an unsolved square
and temporarily assigns one of its candidates.

If that assignment leads to a contradiction, the
algorithm returns to the previous state and tries
another candidate.

This process continues until a valid solution is
found or all possible branches have been exhausted.

## Revised Algorithm Design

```mermaid
flowchart TD
    A[Load puzzle] --> B{Valid starting grid?}
    B -->|No| C[Reject invalid puzzle]
    B -->|Yes| D[Initialize Grid of Potential]
    D --> E[Propagate constraints]
    E --> F{Contradiction?}
    F -->|Yes| G[Backtrack]
    F -->|No| H{Puzzle complete?}
    H -->|Yes| I[Return solution]
    H -->|No| J[Select square using MRV]
    J --> K[Try candidate assignment]
    K --> E
    G --> L{Alternatives remain?}
    L -->|Yes| K
    L -->|No| M[Return failure to parent]
```

## Pseudoku

The original project included pseudocode titled
"Pseudoku."

The following revised pseudocode retains the original
Grid of Potential concept while adding constraint
propagation, heuristic selection, backtracking,
and explicit termination conditions.

```text
function solve_sudoku(puzzle):

    if not valid_starting_grid(puzzle):
        return INVALID_PUZZLE

    grid = initialize_grid_of_potential(puzzle)

    result = search(grid)

    if result == FAILURE:
        return NO_SOLUTION

    return result


function initialize_grid_of_potential(puzzle):

    for each square in puzzle:

        if square contains a given digit:
            grid[square] = {given digit}

        else:
            grid[square] = {1,2,3,4,5,6,7,8,9}

    return grid


function propagate_constraints(grid):

    repeat:

        changed = false

        for each square in grid:

            if grid[square] is empty:
                return CONTRADICTION

            if grid[square] contains exactly one digit:

                value = the remaining digit

                for each peer of square:

                    if value exists in grid[peer]:

                        remove value from grid[peer]
                        changed = true

                        if grid[peer] is empty:
                            return CONTRADICTION

    until changed == false

    return grid


function search(grid):

    grid = propagate_constraints(grid)

    if grid == CONTRADICTION:
        return FAILURE

    if every square contains exactly one digit:
        return grid

    square = unsolved square with fewest candidates

    for each candidate in grid[square]:

        trial_grid = independent copy of grid

        trial_grid[square] = {candidate}

        result = search(trial_grid)

        if result != FAILURE:
            return result

    return FAILURE
```

Each recursive search operates on an independent copy
of the candidate grid, preventing unsuccessful
assignments from altering the parent search state.

The pseudocode assumes that the starting-grid validation
checks dimensions, permitted digits, and conflicting
givens, and that peer relationships exclude the square
itself.

## Computational Complexity

### Original Analysis

The original analysis considered a puzzle with
40 solved squares and 41 unsolved squares.

Each unsolved square was compared with eight other
squares in each of its three units.

The original calculation was:

```text
41 × (3 × 8) = 984 comparisons
```

This calculation describes a possible number of peer
visits during a single traversal, rather than the
complexity of solving the entire puzzle.

It also counts some peers more than once because
rows, columns, and boxes overlap.

### Revised Analysis

For a standard Sudoku puzzle, each square has
20 distinct peers:

- 8 peers in its row
- 8 peers in its column
- 4 additional peers in its box

For the original example of 41 unsolved squares,
a single traversal of their distinct peers would
involve:

```text
41 × 20 = 820 peer visits
```

This does not include repeated propagation,
candidate-management overhead, or backtracking.

### Generalized Board Size

Let:

- n represent the number of squares along one side
  of the board.
- p represent the number of permitted digits.
- m represent the number of initially unsolved squares.

For standard Sudoku:

```text
n = 9
p = 9
```

A generalized board contains n² squares.

Each square has O(n) peers, assuming conventional
Sudoku units and constant-time candidate-set operations.

A traversal of all squares therefore requires
O(n³) peer-processing work.

This describes a single traversal, not the complete
constraint-propagation process.

Additional traversals may be required as candidate
values are eliminated.

### Exhaustive Search

In the worst case, each of the m unsolved squares
could have up to p candidate values.

The number of possible complete assignments is
bounded by:

```text
p^m
```

The exhaustive search space therefore grows
exponentially with the number of unsolved squares.

Constraint propagation and heuristic selection can
substantially reduce the number of branches explored
in practice.

However, they do not eliminate the exponential
worst-case search space for this algorithm.

The total execution time also includes the work
required to propagate constraints and manage the
candidate grid at each explored search node.

## Correctness and Termination

The original project described an agent capable of
solving a Sudoku game given any starting state.

The revised design distinguishes several possible
outcomes.

| Starting state | Expected outcome |
| --- | --- |
| Valid puzzle with a unique solution | Return the solution. |
| Valid puzzle with multiple solutions | Return the first solution found. |
| Invalid starting grid | Reject the input. |
| Valid starting grid with no solution | Exhaust the search and return failure. |
| Already completed valid puzzle | Return the existing solution. |

The revised algorithm does not attempt to establish
whether a puzzle has a unique solution.

A uniqueness check would require continuing the search
after finding the first solution.

## Proposed Validation Strategy

The following test cases would be appropriate for
a future implementation.

| Test case | What it validates |
| --- | --- |
| Nearly completed puzzle | Candidate elimination |
| Easy puzzle | Repeated constraint propagation |
| Difficult puzzle | Heuristic selection and backtracking |
| Duplicate given digits | Input validation |
| Consistent givens with no solution | Exhaustive search termination |
| Completed valid puzzle | Successful immediate termination |
| Puzzle with multiple solutions | First-solution behavior |

These are proposed tests, not recorded test results.

The revised algorithm has not been implemented or
executed as part of version 1.1.

## Technical and Editorial Review

| Original 2016 design | Revised 2026 design |
| --- | --- |
| Grid of Potential | Retained as the central candidate-set representation |
| Squares described as search-tree vertices | Constraint graph distinguished from search tree |
| Candidate elimination classified as brute force | Identified as constraint propagation |
| Peer visits treated as complete search complexity | Traversal cost distinguished from exhaustive search |
| Heuristics considered potentially inappropriate for unique solutions | Heuristics combined with complete backtracking |
| Search functions left as conceptual placeholders | More complete algorithmic pseudocode |
| Solution assumed for any starting state | Explicit validation, contradiction, and failure handling |

The revised design builds upon the original
human-inspired approach while addressing limitations
identified during technical review.

## Use of Generative AI

Version 1.0 represents my original academic work
from 2016, independently researched and written
without generative AI assistance.

For version 1.1, I collaborated with OpenAI's
ChatGPT (I call him Gary) to review the original
material, identify technical inaccuracies, improve
the organization, and refine the presentation for
a contemporary developer audience.

Unlike the array reversal project, this revision
includes substantive changes to the original
conceptual algorithm design.

These changes include a more formal treatment of
constraint propagation, heuristic search,
backtracking, complexity analysis, and termination.

My original Grid of Potential concept and
human-inspired problem-solving approach remain
central to the revised design.

This project demonstrates the use of generative AI
as a collaborative technical review and design tool,
while preserving the provenance of the original work.

The author retains responsibility for reviewing
and approving all proposed changes.

## Historical References

The following references were associated with the
original academic work. They are retained for
historical context and have not been independently
revalidated for this revision.

- Cornell University. (n.d.).
  The Math Behind Sudoku: Some More Interesting Facts.
  http://www.math.cornell.edu/~mec/Summer2009/Mahmood/More.html

- Marshall, D. (1997). Heuristic search.
  http://www.cs.cf.ac.uk/Dave/AI2/node23.html

- Sudoku. (n.d.). How to play Sudoku.
  https://www.sudoku.com/

## Version History

| Version | Date | Description |
| --- | --- | --- |
| 1.0 | December 2026 | Original 2016 academic conceptual design and analysis, presented in Markdown without technical corrections. |
| 1.1 | December 2026 | AI-assisted technical, algorithmic, and editorial revision. Introduced formal constraint propagation, MRV heuristic selection, backtracking, revised complexity analysis, and proposed validation tests. |

## Academic Context

- Author: Jill Headen
- Course: CS627 — Design and Analysis of Algorithms
- Assignment: IP5 Key Assignment — AI Sudoku Solver
- Institution: Colorado Technical University
- Degree: Master of Science in Computer Science
- Concentration: Software Engineering
- Original project: 2016
- Course grade: A
