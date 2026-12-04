-- Unique Users Per Client Per Month

select
    client_id,
    DATE_PART('month', time_id) as month,
    count(distinct user_id) as users_num
from fact_events
group by client_id,DATE_PART('month', time_id);
