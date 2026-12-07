# Users Missing Phone Numbers

import pandas as pd

result = fintech_app_users[fintech_app_users["phone_number"].isna()][['user_id', 'user_name']]
result.rename(columns={'user_id':'user ID', 'user_name':'name'})
