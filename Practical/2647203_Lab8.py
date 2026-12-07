"""
Lab Exercise 8:
0/1 Knapsack Problem using Bottom-Up Dynamic Programming (2-D and 1-D DP)
"""


# 2-D Dynamic Programming Solution
def knapsack_2d(n, W, weights, values):
    # Construct 2-D DP table dp[n+1][W+1] initialized to 0 (row 0 and col 0 are 0)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    # Fill the table using the 0/1 Knapsack recurrence
    for i in range(1, n + 1):
        w_i = weights[i - 1]
        v_i = values[i - 1]
        for c in range(1, W + 1):
            if w_i > c:
                # Item i-1 cannot fit in capacity c
                dp[i][c] = dp[i - 1][c]
            else:
                # Max of excluding or including item i-1
                dp[i][c] = max(dp[i - 1][c], v_i + dp[i - 1][c - w_i])

    max_value = dp[n][W]

    # Backtrack from dp[n][W] to identify selected items
    selected_items = []
    total_weight = 0
    c = W
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            # Item i-1 was included
            item_idx = i - 1
            selected_items.append(item_idx)
            total_weight += weights[item_idx]
            c -= weights[item_idx]

    # Reverse so item indices are in increasing order
    selected_items.reverse()

    # Release 2-D DP table memory
    free_dp_2d(dp)

    return max_value, selected_items, total_weight


# 1-D Space-Optimized Dynamic Programming Solution
def knapsack_1d(n, W, weights, values):
    # Single 1-D DP array of size W+1 initialized to 0
    dp = [0] * (W + 1)

    # Update capacities from W down to w[i] so each item is used at most once
    for i in range(n):
        w_i = weights[i]
        v_i = values[i]
        for c in range(W, w_i - 1, -1):
            dp[c] = max(dp[c], v_i + dp[c - w_i])

    max_value = dp[W]

    # Release 1-D DP array memory
    free_dp_1d(dp)

    return max_value


# Memory Cleanup
def free_dp_2d(dp):
    # Clear each row and then the outer list
    if dp is not None:
        for row in dp:
            row.clear()
        dp.clear()


def free_dp_1d(dp):
    # Clear the 1-D DP list
    if dp is not None:
        dp.clear()


# Display Output Helper
def display_knapsack_results(n, W, weights, values):
    max_val_2d, selected_items, total_weight = knapsack_2d(n, W, weights, values)
    max_val_1d = knapsack_1d(n, W, weights, values)

    print("  [2-D DP Approach]")
    print(f"    Maximum Value: {max_val_2d}")
    if not selected_items:
        print("    No Items Selected")
    else:
        print("    Selected Items:", " ".join(map(str, selected_items)))
    print(f"    Total Weight: {total_weight}")

    print("  [1-D DP Approach]")
    print(f"    Maximum Value: {max_val_1d}")


# Take Input from the User
def user_input():
    try:
        print("Enter n, W:")
        line = input().split()
        while not line:
            line = input().split()
        n, W = int(line[0]), int(line[1])

        weights = []
        values = []
        print("Enter Item Details (weight value):")
        for _ in range(n):
            item = input().split()
            while not item:
                item = input().split()
            weights.append(int(item[0]))
            values.append(int(item[1]))

        print("\n0/1 Knapsack Results:")
        display_knapsack_results(n, W, weights, values)
    except ValueError as e:
        print(f"Error: {e}")
    except EOFError:
        pass


# Test Case Helper Function
def run_test(test_num, name, n, W, weights, values):
    print("-" * 60)
    print(f"Test Case {test_num}: {name}")
    print(f"Items (n): {n}, Capacity (W): {W}")
    items = list(zip(weights, values))
    print(f"Items (w, v): {items}")
    print("Output:")
    display_knapsack_results(n, W, weights, values)
    print()


if __name__ == "__main__":
    # Test Case 1: Example 1 from Lab Sheet
    w_tc1 = [3, 2, 1, 4, 3, 2]
    v_tc1 = [40, 30, 15, 50, 35, 25]
    run_test(1, "Sample Backpack (Lab Sheet Example 1)", 6, 10, w_tc1, v_tc1)

    # Test Case 2: Zero Capacity Knapsack (W = 0)
    run_test(2, "Zero Capacity Knapsack", 3, 0, [2, 3, 4], [10, 20, 30])

    # Test Case 3: No Item Fits (all weights > W)
    run_test(3, "No Item Fits", 3, 4, [5, 6, 10], [20, 30, 50])

    # Test Case 4: Single Item That Fits
    run_test(4, "Single Item Fits", 1, 5, [5], [100])

    # Test Case 5: All Items Fit Within Capacity
    run_test(5, "All Items Fit", 4, 15, [2, 3, 4, 5], [10, 20, 30, 40])

    # Test Case 6: Zero-Value Items Included in Input
    run_test(6, "Zero-Value Items", 3, 5, [2, 3, 4], [0, 25, 0])

    try:
        if input("Do you want to try Custom inputs (Y/N): ").upper() == 'Y':
            user_input()
    except EOFError:
        pass
