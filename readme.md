# n-queens solver

Solver for the n-queens problem using a back-tracking algorithm.

The solver works by creating a list of numbers from 1 to n, where each number represents a column, and for each row chooses one of this columns. This method initially avoid the two trivial collisions/requirements: two queens can't be on the same column or row. As for the diagonals, after each queen is chosen, she is then checked against the other queens and if a collision is found, another column is chosen. If no column is viable on the current row, the algorithm goes back a step and chooses another column for the previous queen.

Implementation-wise it's probably fairly poor and slow due to the language chosen and overall lack of optimization. No actual comparison was made with any other existing solver, as this is just an implementation exercise/example.

As it is back-tracking, the algorithm goes back-and-forth trying to position all queens and stops whenever they are all set. And as it is the n-queens problem, there's a solution for all natural values of _n_ except 2 and 3.

## Usage
- `python nqueens.py <n>` to run the solver for _n_ queens.

## References
- https://en.wikipedia.org/wiki/Eight_queens_puzzle