with error_counts as 
(select date(first_at) as error_date,
count(err_id) as error_count from err_tracks group by date(first_at))
select error_date,
error_count,
lag(error_count,1,null) over (order by error_date) as prev_count,
error_count - lag(error_count,1,null) over (order by error_date) as day_over_day_change
from error_counts
