with day_week as 
(select event_type, DAYOFWEEK(event_timestamp) as day from event_data)
select event_type, 
count(case when day in (1,7) then 1 END) as weekend_count,
count(case when day not in (1,7) then 1 END) as weekday_count
from day_week
group by event_type
order by weekend_count desc
