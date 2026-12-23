def hourly_event_counts(logs: list[tuple[str, str]]) -> dict[str, dict[str, int]]:
  result = {}
  for x, y in logs:
    print(result)
    if x[:13] in result:
      if y in result[x[:13]]:
        result[x[:13]][y] =result[x[:13]][y] +1
      else:
        result[x[:13]][y] =1
    else:
      result[x[:13]] = {y:1}
      
  return result
      
    
