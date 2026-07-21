"""
Phase 6: Recursion & Backtracking - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

print("=== Example 1: Basic Recursion (Factorial) ===")
def factorial(n):
    # Base case
    if n <= 1:
        return 1
    # Recursive case
    return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")


print("\n=== Example 2: Fibonacci (Naive vs Memoized) ===")
# Naive approach (Exponential Time O(2^N))
def fib_naive(n):
    if n <= 1: return n
    return fib_naive(n-1) + fib_naive(n-2)

# Memoized approach (Linear Time O(N))
def fib_memo(n, memo=None):
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
        
    if n <= 1:
        return n
        
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

print(f"Fibonacci(10) Naive: {fib_naive(10)}")
print(f"Fibonacci(50) Memoized: {fib_memo(50)}")


print("\n=== Example 3: Tower of Hanoi ===")
# Classic recursive problem
def tower_of_hanoi(n, source, destination, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    tower_of_hanoi(n-1, source, auxiliary, destination)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n-1, auxiliary, destination, source)

print("Solving Tower of Hanoi for 3 disks:")
tower_of_hanoi(3, 'A', 'C', 'B')


print("\n=== Example 4: Backtracking Template (Generating Subsets) ===")
# Step by step visualization of subset generation
def generate_subsets(nums):
    result = []
    
    def backtrack(start_index, current_subset):
        # Add a copy of current_subset to result
        result.append(list(current_subset))
        print(f"  Adding subset: {current_subset}")
        
        for i in range(start_index, len(nums)):
            # CHOOSE
            current_subset.append(nums[i])
            print(f"  Choose {nums[i]} -> {current_subset}")
            
            # EXPLORE
            backtrack(i + 1, current_subset)
            
            # UNCHOOSE (Backtrack)
            removed = current_subset.pop()
            print(f"  Unchoose {removed} -> {current_subset}")
            
    print(f"Starting backtracking for {nums}...")
    backtrack(0, [])
    return result

print(f"Final Subsets: {generate_subsets([1, 2])}")


print("\n=== Example 5: N-Queens Walkthrough (4x4) ===")
def solve_n_queens_4x4():
    n = 4
    board = [["."] * n for _ in range(n)]
    
    # Check if placing a queen is safe
    def is_safe(row, col):
        # Check column
        for r in range(row):
            if board[r][col] == "Q": return False
        
        # Check upper left diagonal
        r, c = row, col
        while r >= 0 and c >= 0:
            if board[r][c] == "Q": return False
            r -= 1; c -= 1
            
        # Check upper right diagonal
        r, c = row, col
        while r >= 0 and c < n:
            if board[r][c] == "Q": return False
            r -= 1; c += 1
            
        return True

    def backtrack(row):
        if row == n:
            # Found a solution
            print("Found valid configuration:")
            for r in board:
                print(" ".join(r))
            print("")
            return
            
        for col in range(n):
            if is_safe(row, col):
                # Choose
                board[row][col] = "Q"
                # Explore
                backtrack(row + 1)
                # Unchoose
                board[row][col] = "."

    backtrack(0)

solve_n_queens_4x4()
