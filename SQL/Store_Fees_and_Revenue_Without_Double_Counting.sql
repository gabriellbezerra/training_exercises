/*
5. Store Fees and Revenue Without Double Counting

Difficulty: Medium
Topics: Data Modelling, Joins, Aggregations

Tables:

orders:
    - order_id
    - store_id
    - delivery_fee

    Contains one row per order.

order_items:
    - order_id
    - product_id
    - qty
    - unit_price

    Contains one row per product on an order.

Task:

For every store with orders, return:
    - store_id
    - fees: the sum of delivery fees, counting each order only once.
    - revenue: the sum of qty * unit_price for all its items.

Requirements:
    - Avoid double counting delivery fees.
    - An order may have no items yet; its delivery fee must still count.
    - A store with no items must have revenue equal to 0.
    - Return one row per store with orders.
*/

SELECT
    store_id,
    (
        SELECT
            SUM(o2.delivery_fee) AS fees
        FROM orders o2
        WHERE o.store_id = o2.store_id
        GROUP BY store_id
    ) AS fees,
    coalesce(SUM(oi.unit_price * oi.qty), 0) AS revenue
FROM orders o
LEFT JOIN order_items oi
ON o.order_id = oi.order_id
GROUP BY o.store_id
