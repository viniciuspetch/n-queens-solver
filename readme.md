# n-queens solver

Solver for the n-queens problem using a back-tracking algorithm.

The solver works by creating a list of numbers from 1 to n, where each number represents a column, and for each row chooses one of this columns. This method initially avoid the two trivial collisions/requirements: two queens can't be on the same column or row. As for the diagonals, after each queen is chosen, she is then checked against the other queens and if a collision is found, another column is chosen. If no column is viable on the current row, the algorithm goes back a step and chooses another column for the previous queen.

Implementation-wise it's fairly poor and slow due to the language chosen and overall lack of optimization.

As it is back-tracking, the algorithm goes back-and-forth trying to position all queens and stops whenever they are all set. And as it is the n-queens problem, there's a solution for all natural values of _n_ except 2 and 3.

References:
- https://en.wikipedia.org/wiki/Eight_queens_puzzle