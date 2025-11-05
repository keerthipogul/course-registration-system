# Subset Sum Problem using Backtracking

def find_subsets(S, d):
    result = []

    def backtrack(start, path, total):
        # If subset sum equals target, save it
        if total == d:
            result.append(path[:])
            return
        # Stop exploring if total exceeds target
        if total > d:
            return
        # Explore further subsets
        for i in range(start, len(S)):
            path.append(S[i])
            backtrack(i + 1, path, total + S[i])
            path.pop()

    backtrack(0, [], 0)
    return result


# --- Example Input ---
S = [1, 2, 5, 6, 8]
d = 9

# --- Compute ---
subsets = find_subsets(S, d)

# --- Display Output ---
if subsets:
    print(f"Subsets with sum {d} are:")
    for s in subsets:
        print(s)
else:
    print("No subset found with the given sum.")
