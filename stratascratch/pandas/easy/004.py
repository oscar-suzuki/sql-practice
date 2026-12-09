# Import your libraries
import pandas as pd

# Start writing code
null_count = techcorp_workforce[techcorp_workforce["phone_number"].isna()]["id"].nunique()
total_count = techcorp_workforce["id"].nunique()

null_ratio = null_count / total_count

result = pd.DataFrame({'null_phone_ratio': [null_ratio]})
