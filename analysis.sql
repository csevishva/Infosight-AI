-- Run with psql from the project folder in a new database.
BEGIN;
CREATE TABLE infosight_quarters (
period text PRIMARY KEY,
revenue numeric NOT NULL,
operating numeric NOT NULL,
net numeric NOT NULL,
employees numeric NOT NULL,
attrition numeric NOT NULL,
utilization numeric NOT NULL,
clients numeric NOT NULL,
top10 numeric NOT NULL,
financial_services numeric NOT NULL,
retail numeric NOT NULL,
communication numeric NOT NULL,
energy_utilities numeric NOT NULL,
manufacturing numeric NOT NULL,
hi_tech numeric NOT NULL,
life_sciences numeric NOT NULL,
others numeric NOT NULL,
north_america numeric NOT NULL,
europe numeric NOT NULL,
rest_world numeric NOT NULL,
india numeric NOT NULL,
source text NOT NULL
);
\copy infosight_quarters FROM 'quarters.csv' WITH (FORMAT csv, HEADER true)
CREATE VIEW infosight_years AS
SELECT left(period,4) AS fy, sum(revenue) AS revenue_cr, sum(operating) AS operating_cr,
 sum(net) AS net_cr, round(100*sum(operating)/sum(revenue),2) AS margin_pct
FROM infosight_quarters GROUP BY 1;
SELECT *, round(100*(revenue_cr/lag(revenue_cr) over(order by fy)-1),2) AS yoy_pct FROM infosight_years ORDER BY fy;
SELECT period, utilization-lag(utilization,4) over(order by period) AS utilization_change_pp,
 europe-lag(europe,4) over(order by period) AS europe_change_pp FROM infosight_quarters ORDER BY period;
COMMIT;
