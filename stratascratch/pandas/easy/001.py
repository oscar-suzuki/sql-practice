# Unique Users Per Client Per Month

import pandas as pd

res = (
    fact_events.groupby(
        [fact_events["client_id"], fact_events["time_id"].dt.month]
    )["user_id"].nunique().reset_index()
)
res = res.rename(columns={"time_id": "month", "user_id": "users_num"})
