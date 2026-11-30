-- find 2nd highest uniquer salary on the record
-- if theres no 2nd highest salary rank just return null
-- never skip num is dense_rank

WITH salary_cte AS (
SELECT
    salary,
    DENSE_RANK() OVER( 
    ORDER BY salary DESC
    ) AS salary_rank
FROM
  employees
)
SELECT
  MAX(salary) AS second_highest_salary -- If theres no 2nd highest salary MAX will return NULL instead of 0
FROM
  salary_cte
WHERE
  salary_rank = 2;

-- Other alternative SELECT MAX(salary) AS second_highest_salary FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);
