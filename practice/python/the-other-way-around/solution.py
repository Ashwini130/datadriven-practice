def invert_dict(d: dict) -> dict:
  result = {}
  for key in d:
    if d[key] in result:
      result[d[key]].append(key)
    else:
      result[d[key]] = [key]
      
  for key in result:
    result[key] = sorted(result[key])
  return result
