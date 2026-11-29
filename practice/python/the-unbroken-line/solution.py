def longest_distinct_window(id_cells: list[str]) -> int:
  # Convert the numbers in the id_cells into integers
  nums = [int(x) for x in id_cells]
  # Create an empty set and list
  seen_sets = set()
  max_len = 0
  left = 0
  
  # Loop the pointer moving to right direction first
  for i in range(len(nums)):
    while nums[i] in seen_sets:
      seen_sets.remove(nums[left])
      left += 1
      
    seen_sets.add(nums[i])
    max_len = max(max_len, len(seen_sets))
    
  return max_len
      
        

      
    
  


  
