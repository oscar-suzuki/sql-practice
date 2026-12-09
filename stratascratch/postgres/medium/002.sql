-- Flags per Video

select video_id,
    count(distinct (user_firstname,user_lastname)) as unique_user_count
from user_flags
where flag_id is not null
group by video_id;
