"""THE QUESTION GOES HERE
Let's learn about list comprehensions! You are given three integers  and  representing the dimensions of a cuboid along with an integer . Print a list of all possible coordinates given by  on a 3D grid where the sum of  is not equal to . Here, . Please use list comprehensions rather than multiple loops, as a learning exercise.

Example




All permutations of  are:
.

Print an array of the elements that do not sum to .


Input Format

Four integers  and , each on a separate line.

Constraints

Print the list in lexicographic increasing order.

Sample Input 0

1
1
1
2
Sample Output 0

[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]]
Explanation 0

Each variable  and  will have values of  or . All permutations of lists in the form .
Remove all arrays that sum to  to leave only the valid permutations.

Sample Input 1

2
2
2
2
Sample Output 1

[[0, 0, 0], [0, 0, 1], [0, 1, 0], [0, 1, 2], [0, 2, 1], [0, 2, 2], [1, 0, 0], [1, 0, 2], [1, 1, 1], [1, 1, 2], [1, 2, 0], [1, 2, 1], [1, 2, 2], [2, 0, 1], [2, 0, 2], [2, 1, 0], [2, 1, 1], [2, 1, 2], [2, 2, 0], [2, 2, 1], [2, 2, 2]]

"""
#THE ANSWER GOES HERE

if __name__ == '__main__':
    # This condition checks if the script is being run directly (not imported as a module)
    # If true, the code inside executes
    
    # Read first integer from input: maximum value for i coordinate (0 to x inclusive)
    x = int(input())
    
    # Read second integer from input: maximum value for j coordinate (0 to y inclusive)
    y = int(input())
    
    # Read third integer from input: maximum value for k coordinate (0 to z inclusive)
    z = int(input())
    
    # Read fourth integer from input: the sum to exclude (i + j + k should NOT equal n)
    n = int(input())
    
    # Create a list using list comprehension with nested loops
    # This generates all possible 3D coordinates [i, j, k] within the given ranges
    # but excludes coordinates where the sum equals n
    
    result = [
        [i, j, k]                    # Create a coordinate list [i, j, k]
        for i in range(x + 1)        # Outer loop: i goes from 0 to x (inclusive)
        for j in range(y + 1)        # Middle loop: j goes from 0 to y (inclusive)
        for k in range(z + 1)        # Inner loop: k goes from 0 to z (inclusive)
        if (i + j + k != n)          # Filter condition: only include if sum is NOT equal to n
    ]
    
    # Print the final list of all valid coordinates
    print(result)
