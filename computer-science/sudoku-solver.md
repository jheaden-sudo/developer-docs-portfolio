# AI Sudoku Solver

**Version 1.0 — Original Academic Writing (2016)**

> This writing sample preserves the original conceptual design,
> pseudocode, and analysis from my graduate coursework.
> Technical corrections and editorial improvements will be
> documented in subsequent versions.

## Project Overview

This project is the conceptual design of an artificial intelligence
agent that will complete a Sudoku game, given any starting state
of the game.

Given the rules for the game as given on the www.sudoku.com
website, these are the terms I will use:

- **Square:** one of the 81 solved or unsolved units of the 9 by 9
  Sudoku board that can contain one digit. Each unsolved square
  has the potential of containing digits 1 through 9.
- **Row:** a horizontal collection of squares that can contain
  only one of each digit ranging from 1 through 9.
- **Column:** a vertical collection of squares
- **Box:** one of the 3 X 3 collections of squares

## State Space

### Describe how you plan to search for the Sudoku solution given a starting state.

An easy-level Sudoku game has about 50% of the 81 squares on
the board “solved” – meaning that the squares of the board
contain only one integer that is not present in the row,
column, or box that contains that solved square.

The unsolved squares each have the potential of containing
any of the numbers that are not present in the rows, columns,
or boxes that contain them. As more squares are solved, this
reduces the potential of the other squares until only one
logical solution for each square of the board exists.
Therefore, I consider each of the unsolved squares to contain
an array of potential answers.

### Clearly define your state space here: What does a vertex in your state traversal tree represent?

A vertex represents a square in the board, either solved
or unsolved. As each vertex is visited, the values of the
solved vertices must be remembered and compared to the
unsolved vertices, so that the values of the solved ones
can be removed from the “potential solution” pool of the
unsolved vertices.

The edges of the state traversal tree represent the shapes
that must be searched according to the rules of Sudoku:
row, column, and box. The algorithm must start from each
unsolved vertex and traverse the three shapes (row, column,
and box) and compare each of the vertices along the path
to what is contained in the original vertex.

If a match is found, that potential integer is removed
from the array of potential answers. When only one element
of the array of potential remains, the original vertex
changes from an unsolved to solved state.

## Part 2b: Traversal Time Complexity

### Assuming you were to naively traverse your state space, what is the upperbound time complexity (in terms of Big-O) of a brute force searching algorithm?

An algorithm working on a Sudoku game with 40 of the 81
squares solved would need to compare each of the 41 unsolved
squares to each of the squares in each of the structures
that contain the values that must be compared to the
original square.

Each of the three structures has 8 squares that contain
either a solved square or another array of potential
values because each structure contains 9 digits, because
the algorithm should be smart enough not to compare the
starting square to itself.

In the worst case, if the value that causes the original
square to change to a solved state is not found until
the last square of the last structure, then the algorithm
is making 41 x ( 3 x 8 ) comparisons.

### Present this result in terms of n and p where nxn is the size of the Sudoku board and p is the number of possible numbers (1–9) permitted in a square.

Given that nxn is the size of the board, and that 50% of
the squares will start in a solved and will not need to be
a starting point of the algorithm, nxn/2 is the size of
the board.

Therefore the number of possible entries (p) being compared
to about half of the squares in the board given in terms
of p and n would be:

`p[(n-1) x (n-1)] / 2`

## Part 2c: Heuristic Search

### What type of heuristic search would you employ to search this state space in hopes to reduce the search time?

According to Dave Marshall:

> A heuristic is a method that
> - might not always find the best solution
> - but is guaranteed to find a good solution in reasonable time.

(Marshall 1997)

According to the Mathematics department at Cornell University:

> A well-formed Sudoku puzzle is one that has a unique solution.

(Cornell, n.d.)

Therefore, I could argue (but I know I should not) that
applying heuristic techniques to a problem that requires
one unique solution might not be the best practice, unless
I am doing so in an attempt to better understand heuristic
techniques. Which, given that this is an algorithm class,
I am.

I could apply the Greedy Algorithm and simply insert a
value into the unsolved square and then backtrack later
if the value is proved to be an inaccurate possibility.

### Think about the problem and how you might search this state-space tree.

I would apply my original “brute force” solution, rather
than a heuristic one, but I would add another part to
the algorithm that searches each of the columns, rows,
and boxes to find structures that have 8 of their 9
squares solved.

This is how I approach Sudoku games when I have the
luxury of being a human who can scan the contents of
the board as a whole. I look for the “easy ones” and
solve those first.

## Part 2d: Pseudocode

### Create pseudocode that finds the solution to a Sudoku game using a brute force search or using your heuristic discussed above. To simplify this task, assume that you have standard data structures available to you, such as stacks and queues.

I am pseudocoding the solution that is closest to how
I approach a Sudoku game, and I am assuming that it
would be considered a “brute force” approach.

### Pseudoku

```text
// Initialize 9 x 9 array of arrays.
// This is the “Grid of Potential.”

//outer loop defines the rows
for (i = 0 ; i < 9 ; i++){
    //inner loop defines the columns
    for (j = 0 ; j < 9 ; j++){
        Grid[j] = [1, 2, 3, 4, 5, 6, 7, 8, 9]; //put an array in each square
    }
}

//Load game
// Grid of Potential is subjected to a loop
// that replaces arrays of potential integers with solved values

for (elements of Grid){
    if (Grid[elements] == Sudoku_Game[solved_value]){
        Grid[elements]== solved;
    } else {
        go to next Grid element ;
    }
}

//Define search pattern shapes

// row
function search_row(Grid[element]){
    //seach the rest of the elements in the row
}

// column
function search_column(Grid[element]){
    //seach the rest of the elements in the column
}

// box
function search_box(Grid[element]){
    //seach the rest of the elements in the box
    //the direct way is to define a box with a Case statement
    case (Grid[element]){
        //look for which one of the 9 boxes on the board
        //contains the coordinates of the Grid element being searched
    }
}

//Loop through the Grid until you find an unsolved square
//pass the coordinated of the unsolved square to each of the search pattern shapes
//when a match is found, remove that element from the unsolved element's array and check to //see how many elements the array contains
//When the array contains only 1 element, then the square is considered "solved"

for (elements of Grid){
    if (current element != solved){
        search_row(element);
        search_column(element);
        search_box(element);
    }
}

}//end Pseudoku
```

## References

Cornell University. (n.d.) The Math Behind Sudoku:
Some More Interesting Facts.
Retrieved from:
http://www.math.cornell.edu/~mec/Summer2009/Mahmood/More.html

Marshall, D. (1997). Heuristic search.
Retrieved from:
http://www.cs.cf.ac.uk/Dave/AI2/node23.html

Sudoku. (n.d.). How to play Sudoku.
Retrieved from: www.sudoku.com.

## Version History

| Version | Date | Description |
| --- | --- | --- |
| 1.0 | December 2026 | Original 2016 academic conceptual design and analysis, adapted to Markdown without technical or editorial corrections. |

## Academic Context

- Author: Jill Headen
- Course: CS627 — Design and Analysis of Algorithms
- Assignment: IP5 Key Assignment — AI Sudoku Solver
- Institution: Colorado Technical University
- Degree: Master of Science in Computer Science
- Concentration: Software Engineering
- Original project: 2016
- Course grade: A
