USE uber;
SELECT * FROM data;
SELECT incomplete_rides_reason,
       COUNT(*) AS total_rides
FROM data
WHERE incomplete_rides_reason IS NOT NULL
  AND incomplete_rides_reason <> ''
GROUP BY incomplete_rides_reason;