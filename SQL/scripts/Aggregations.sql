--- Q18 Count all rows, the rows that have an Age, and the number of different User_IDs. What do the three numbers tell you?

select count(*), count(age), count(distinct user_id)
from ai_usage;
--- Ans) There are total 300 rows but among 300, 277 does have age and 288 are unique users

--- Q19 How many students and how many professionals are there?

select user_type,
count(user_type) as cnt
from ai_usage
where user_type in ('Student', 'Professional')
group by user_type;

--- Q20 Find the average, lowest and highest Productivity_Score . Round the average to 2 decimals.

select round(avg(productivity_score),2), 
max(productivity_score), 
min(productivity_score)
from ai_usage;

--- Q21 Count users for each AI_Purpose , most popular first.

select ai_purpose, count(ai_purpose)
from ai_usage
group by ai_purpose
order by count(ai_purpose) desc;

--- Q22 Compare the average satisfaction of students and professionals.

select round(avg(satisfaction_score),2) as stu_avg, 
(
select round(avg(satisfaction_score),2) 
from ai_usage 
where user_type = 'Professional'
) as prof_avg
from ai_usage
where user_type = 'Student';

--- Q23 Which countries have more than 20 users?

select country, count(country)
from ai_usage
group by country
having count(country) > 20
order by count(country) desc;

--- Q24 Show each Would_Recommend answer with its count and its percentage of all rows.

select would_Recommend, 
count(would_Recommend), 
round((count(*) * 100.0)/(select count(*) from ai_usage),2) as percentage
from ai_usage
group by would_Recommend;

--- Q25 Show the average productivity for each AI_Purpose , but only for purposes with at least 25 users.

select ai_purpose, count(user_id), round(avg(productivity_score),2)
from ai_usage
group by ai_purpose
having count(user_id) >= 25
order by count(user_id) desc;

--- Q26 Do users who rate AI as more accurate also report higher productivity? Show average productivity foreach Accuracy_Rating .

select accuracy_rating, round(avg(productivity_score),2) as avg_productivity_score
from ai_usage
group by accuracy_rating
order by accuracy_rating;

--- Q27 Group by two columns: count users for every User_Type and AI_Purpose pair. Show the 10 biggestgroups.

select user_type,
ai_purpose,
count(ai_purpose) as cnt_ai_pur
from ai_usage
group by user_type, ai_purpose
order by cnt_ai_pur desc
limit 10;

--- Q28 Find every User_ID that appears more than once.

select user_id,
count(user_id) as cnt_usrs
from ai_usage
group by user_id
having count(user_id) > 1;

--- Q29 List every value typed in the Gender column with how often it appears. What problem do you see?

select gender,
count(gender) as gnd_cnt
from ai_usage
group by gender
order by gnd_cnt desc;

--- Ans) The column has represented same data in different types which are same in meaningfully i.e. Data inconsistancy