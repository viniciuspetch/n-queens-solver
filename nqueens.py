import sys
import timeit


def print_solution(n, solution):
    for i in range(0, n):
        print((" ").join(["Q" if solution[i] == k else "_" for k in range(0, n)]))
    print("")


def check_diagonal(i, j, solution):
    """
    Checks if a queen on row i, column j conflicts with the other queens on the given solution.

    Returns true if there's no conflict or false otherwise
    """
    diagp = j
    diagm = j
    for k in range(1, i + 1):
        diagp += 1
        diagm -= 1
        if solution[i - k] == diagp or solution[i - k] == diagm:
            return False
    return True


def set_layer(n, i, solution, options):
    for index, j in enumerate(options):
        if j in solution:
            continue
        if not check_diagonal(i, j, solution):
            continue
        solution[i] = j
        updatedOptions = options.copy()
        updatedOptions.pop(index)
        found = set_layer(n, i + 1, solution, updatedOptions)
        if found:
            return True
        solution[i] = None
    if i > n - 1:
        print("Found solution")
        print_solution(n, solution)
        return True


def main():
    start = timeit.default_timer()
    if len(sys.argv) != 2:
        return
    n = int(sys.argv[1])
    print(f"Solving for {sys.argv[1]} queens")
    set_layer(n, 0, [None for _i in range(0, n)], [i for i in range(0, n)])
    stop = timeit.default_timer()
    print("Time: ", stop - start)


if __name__ == "__main__":
    main()
