with min_uptime_cte as
(select svc_name, min(uptime) as min_uptime
from svc_health 
where uptime is not null
group by svc_name
),
ranked_uptime_cte as
(select svc_name, min_uptime , 
dense_rank() over (order by min_uptime) as d_rank
from min_uptime_cte)
select svc_name, min_uptime from ranked_uptime_cte  where d_rank<=10  ;
