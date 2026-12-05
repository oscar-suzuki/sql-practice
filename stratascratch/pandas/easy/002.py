# Number of Shipments Per Month

import pandas as pd

amazon_shipment['year_month'] = pd.to_datetime(amazon_shipment['shipment_date']).dt.strftime('%Y-%m')
amazon_shipment['unique_id'] = amazon_shipment['shipment_id'].astype(str) + '_' + amazon_shipment['sub_id'].astype(str)

amazon_shipment.groupby('year_month')['unique_id'].nunique()
