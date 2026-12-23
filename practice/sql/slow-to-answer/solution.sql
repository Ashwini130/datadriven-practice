select svc_name, checked, 
latency,
avg(latency) over 
(partition by svc_name order by checked ROWS BETWEEN 6 PRECEDING and CURRENT ROW) as rolling_avg
from svc_health
order by svc_name, checked
