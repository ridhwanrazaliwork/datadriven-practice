def longest_distinct_window(id_cells: list[str]) -> int:
  # Time Complexity: O(n) — each element is added and removed at most once
  # Space Complexity: O(n) — for the nums list and seen_sets in the worst case

  # Convert the numbers in the id_cells into integers: O(n)
  nums = [int(x) for x in id_cells]
  seen_sets = set()
  max_len = 0
  left = 0

  # Loop the pointer moving to the right: runs n times
  for i in range(len(nums)):
    print(f"\n--- Step i={i}, checking number: {nums[i]} ---")

    # Even though this is a nested while loop, 'left' only ever moves forward
    # (at most n steps total across the whole function), making this O(n) total!
    while nums[i] in seen_sets:
      print(f"  Duplicate {nums[i]} found! Removing from left: {nums[left]}")
      seen_sets.remove(nums[left])
      left += 1

    seen_sets.add(nums[i])
    print(f"  Added {nums[i]} -> Current window set: {seen_sets}")

    max_len = max(max_len, len(seen_sets))
    print(f"  Current length: {len(seen_sets)} | All-time max_len: {max_len}")

  return max_len


# Run it to see the trace!
print("\nFinal Answer:", longest_distinct_window(["10", "20", "010", "30", "40", "50", "20"]))
