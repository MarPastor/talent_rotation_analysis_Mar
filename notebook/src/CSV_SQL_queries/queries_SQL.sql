USE db_abc;

-- 1. Demographic profile leavers
SELECT e.gender, e.marital_status, e.education_field, COUNT(*) AS count
FROM employees AS e
JOIN employee_satisfaction AS es ON e.employee_number = es.employee_number
WHERE attrition = 'Yes'
GROUP BY gender, marital_status, education_field
ORDER BY count DESC; 

-- 2. Departments and the highest turnover
SELECT wc.department, wc.job_role, COUNT(*) AS count
FROM work_conditions AS wc
JOIN employee_satisfaction AS es ON wc.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wc.department, wc.job_role
ORDER BY count DESC;

-- 3. time affects the company?
SELECT wt.years_at_company, COUNT(*) AS count
FROM work_timeline AS wt
JOIN employee_satisfaction AS es ON wt.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wt.years_at_company
ORDER BY wt.years_at_company DESC;

-- 4. salary related to employee turnover?
SELECT wc.salary, COUNT(*) AS count
FROM work_conditions AS wc
JOIN employee_satisfaction AS es ON wc.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wc.salary
ORDER BY count DESC;

SELECT wc.salary, COUNT(*) AS count
FROM work_conditions AS wc
JOIN employee_satisfaction AS es ON wc.employee_number = es.employee_number
WHERE es.attrition = 'No'
GROUP BY wc.salary
ORDER BY count DESC;

-- 5. overtime work have an impact?
SELECT wc.overtime, COUNT(*) AS count
FROM work_conditions AS wc
JOIN employee_satisfaction AS es ON wc.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wc.overtime;

-- 6. job satisfaction low among those who leave?
SELECT es.environment_satisfaction, es.relationship_satisfaction, es.work_life_balance, COUNT(*) AS count
FROM employee_satisfaction AS es
WHERE es.attrition = 'Yes'
GROUP BY es.environment_satisfaction, es.relationship_satisfaction, es.work_life_balance
ORDER BY count DESC;

-- 7. lack of promotion affect?
SELECT wt.years_since_last_promotion, COUNT(*) AS count
FROM work_timeline AS wt
JOIN employee_satisfaction AS es ON wt.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wt.years_since_last_promotion
ORDER BY wt.years_since_last_promotion DESC;

-- 8. training help with retention?
SELECT wt.training_last_year, COUNT(*) AS count
FROM work_timeline AS wt
JOIN employee_satisfaction AS es ON wt.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wt.training_last_year 
ORDER BY wt.training_last_year DESC;

-- 9. distance from home influence in turnover?
SELECT wc.distance_from_home, COUNT(*) AS count
FROM work_conditions AS wc
JOIN employee_satisfaction AS es ON wc.employee_number = es.employee_number
WHERE es.attrition = 'Yes'
GROUP BY wc.distance_from_home
ORDER BY wc.distance_from_home DESC;

-- 10. job satisfaction among employees who stay and those who leave
SELECT es.attrition, es.environment_satisfaction, es.relationship_satisfaction, es.work_life_balance, COUNT(*) AS count
FROM employee_satisfaction AS es
GROUP BY es.attrition, es.environment_satisfaction, es.relationship_satisfaction, es.work_life_balance
ORDER BY es.attrition, count DESC;

-- 11. frequent changes in supervisors have an impact?
SELECT wt.years_with_current_manager, es.attrition, COUNT(*) AS count
FROM work_timeline AS wt
JOIN employee_satisfaction AS es USING (employee_number)
GROUP BY wt.years_with_current_manager, es.attrition
ORDER BY wt.years_with_current_manager;

-- 12. level of job engagement related to employee turnover?
SELECT es.job_involvement, es.attrition, COUNT(*) AS count
FROM employee_satisfaction AS es
GROUP BY es.job_involvement, es.attrition
ORDER BY es.job_involvement; 

-- 13. performance rating influence job retention?
SELECT es.performance_rating, es.attrition, COUNT(*) AS count
FROM employee_satisfaction AS es
GROUP BY es.performance_rating, es.attrition
ORDER BY es.performance_rating;

-- 14. num. previous employers affect employee turnover?
SELECT wt.num_companies_worked, es.attrition, COUNT(*) AS count
FROM work_timeline AS wt
JOIN employee_satisfaction AS es USING (employee_number)
GROUP BY wt.num_companies_worked, es.attrition
ORDER BY wt.num_companies_worked DESC;

-- 15. relationship between job satisfaction level and job role
SELECT wc.job_role, es.environment_satisfaction, es.relationship_satisfaction, es.work_life_balance, COUNT(*) AS count
FROM work_conditions AS wc
JOIN employee_satisfaction AS es ON wc.employee_number = es.employee_number
GROUP BY wc.job_role, es.environment_satisfaction, es.relationship_satisfaction, es.work_life_balance
ORDER BY count DESC;

-- 16. recent training improve job satisfaction
SELECT wt.training_last_year, es.environment_satisfaction, es.attrition, COUNT(*) AS count
FROM work_timeline AS wt
JOIN employee_satisfaction AS es ON wt.employee_number = es.employee_number
GROUP BY wt.training_last_year, es.environment_satisfaction, es.attrition
ORDER BY wt.training_last_year;