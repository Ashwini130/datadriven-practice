def run_length_encoding(s: str):
  if len(s) ==0:
    return s
  if s is None:
    return None
  result = s[0]
  i = 0
  n = len(s)
  j = i+1
  c = 0
  while(i<n and j<n):
    #print(result)
    if s[i] == s[j]:
      c+=1
    else:
      result = result + str(c+1) + s[j]
      c=0
    j = j+1
    i=i+1
  result = result + str(c+1)
  return result
