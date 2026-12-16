with pool_cte as 
(select region, svc_name , amount, acct_id from cloud_costs
union all
 select region, svc_name , amount, acct_id from cost_allocs),
ranked_cte as 
 (select region ,svc_name,amount, 
 row_number() over 
 (partition by region order by amount ) as ranked_asc,
 row_number() over 
 (partition by region order by amount desc) as ranked_desc 
 from pool_cte
 where amount is not null)
 select region,
 MAX(CASE
        WHEN ranked_desc = 1 THEN svc_name
    END) AS most_expensive,
  MAX(CASE
        WHEN ranked_asc = 1 THEN svc_name
    END) AS cheapest from ranked_cte
 group by region
