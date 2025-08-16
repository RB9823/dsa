def backtrack(i, acc):
    # Base case: when we reach the end or a stopping condition
    if i == len(arr):
        # Process the current accumulation as a valid solution
        ans.append(acc[:])  # Make a copy of acc and store it
        return

    # Recursive case: explore options starting from index i
    for j in range(i, len(arr)):
        # Choose: add arr[j] to the current accumulation
        acc.append(arr[j])
        # Explore: recurse from the next index j+1
        backtrack(j + 1, acc)
        # Un-choose: remove the last element to backtrack
        acc.pop()
