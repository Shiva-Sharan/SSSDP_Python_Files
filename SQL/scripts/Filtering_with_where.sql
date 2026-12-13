--- Q8 Show professionals with a Productivity_Score above 9.

select * 
from ai_usage 
where user_type = 'Professional' and productivity_score > 9 
limit 5;

--- Q9 Show users from India or Pakistan using IN. How many rows come back? Why might some Indian usersbe missing?

select *
from ai_usage
where country not in ('Pakistan', 'India') and country = 'India';

--- Ans) Total 71 rows are retrieved. There are no Indian users are missing

--- Q10 Show users whose Satisfaction_Score is between 9 and 10.

select *
from ai_usage
where satisfaction_score between 9 and 10;

--- Q11 List the different professions that contain the word Data.

select *
from ai_usage 
where lower(profession) like '%data%';

--- Q12 Find the rows where AI_Tool is missing.

select *
from ai_usage
where ai_tool is null;

--- Q13 Show students from Canada or the United States who gave a satisfaction score of 8 or more. Why are the brackets needed?

select * 
from ai_usage
where country in ('Canada', 'United States') and satisfaction_score >= 8;

--- Ans) Brackets are needed because when using 'or' operator multiple times we can go with in operator without repeating.

--- Q14 Show users whose AI_Purpose is not Coding, Writing or Studying. Do rows with a missing purpose appear?

select *
from ai_usage
where ai_purpose not in ('Coding', 'Writing', 'Studying');

--- Ans) Yes, rows with null values still appeared

--- Q15 Find users who would not recommend AI even though their satisfaction score is 8 or higher.

select *
from ai_usage
where would_recommend = 'No' and satisfaction_score >= 8;

--- Q16 Find rows where  Age was typed with the text yrs instead of a plain number.

select *
from ai_usage
where age like '%yrs%';

--- Q17 Show rows where Age or Country is missing.

select *
from ai_usage
where age is null;