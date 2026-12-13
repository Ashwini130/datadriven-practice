def max_avg_subarray(nums, k):
  maxavg = float("-inf")
  start = 0 
  if k > len(nums):
    return None
  end = k
  while end <= len(nums):
    n = start
    interim_sum = 0
    while(n!=end):
      #print(k)
      interim_sum = interim_sum + nums[n]
      n=n+1
    interim_avg = interim_sum/k
    if interim_avg>maxavg:
      maxavg = interim_avg
    start = start+1
    end = end + 1
  return maxavg
