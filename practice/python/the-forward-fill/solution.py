def forward_fill(values: list) -> list:
  i = 0
  for j in range(1,len(values)):
    if values[j] is None:
      values[j] = values[i]
    i = j
  return values
