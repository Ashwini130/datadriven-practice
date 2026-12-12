with rownum_cte as 
(select *, 
dense_rank() over 
(order by amount desc) as drank
from cloud_costs)
select * from rownum_cte where drank <=5
