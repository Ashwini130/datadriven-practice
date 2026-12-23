def longest_unique_substr(s):
  start = 0 
  maxlen = 0
  elements = {}
  
  
  for end in range(len(s)):
    char = s[end]
    if char in elements and elements[char] >= start:
      start = elements[char] +1
    elements[char] = end
    maxlen = max(maxlen, end-start+1)
     
        
  return maxlen
