-- theres duplicates under the same event uuid and event ts
--  the first event is the event name of their earliest event
-- they want the user_id with the first event, no user id please remove

WITH unique_del as (
  SELECT 
      user_id,
      event_name, event_ts,
      ROW_NUMBER() OVER(PARTITION BY user_id ORDER BY event_ts ASC) AS earliest_row
  FROM 
    app_event_deliveries
  WHERE user_id IS NOT NULL
)
SELECT 
  user_id, event_name as first_event
FROM 
  unique_del
WHERE earliest_row = 1;
