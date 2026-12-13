--- SELECT, ORDER BY and LIMIT

--- Q1 Show the first 5 rows of ai_usage with every column

select * from ai_usage
limit 5;

--- Q2 Show only User_ID, Country and User_Type for the first 10 rows.

select user_id, country, user_type from ai_usage
limit 10;

--- Q3 List every different AI_Purpose once, in alphabetical order.

select distinct ai_purpose from ai_usage
order by ai_purpose;

--- Q4 Show User_ID as id, Satisfaction_Score as satisfaction, and the productivity score turned intoa percentage (score × 10) as productivity_pct. First 5 rows only.

select user_id as id,
satisfaction_score as satisfaction,
(productivity_score * 10) as productivity_pct
from ai_usage
limit 5;

--- Q5 Show the 10 users with the highest Productivity_Score (User_ID, User_Type, score). Break ties byUser_ID.

select user_id, 
user_type, 
productivity_score
from ai_usage
where productivity_score is not null
order by productivity_score desc
limit 10;

--- Q6 Sort by two columns: User_Type A→Z, then Satisfaction_Score highest first. Show 10 rows.

select * from ai_usage
order by user_type asc, satisfaction_score desc;

--- Q7 Using OFFSET, show the users ranked 6th to 10th by Productivity_Score (same order as question 5).

select * from ai_usage
where productivity_score is not null
order by productivity_score desc
limit 10
offset 6;