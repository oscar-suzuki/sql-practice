-- Number of Shipments Per Month

SELECT TO_CHAR(shipment_date, 'YYYY-MM') AS year_month,
    COUNT(DISTINCT (shipment_id, sub_id))
FROM amazon_shipment
GROUP BY 1;
