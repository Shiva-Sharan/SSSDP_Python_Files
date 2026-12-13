--- Q38 How many users have a productivity score above the overall average?

select count(user_id) as users_above
from ai_clean
where productivity_score > (SELECT round(avg(productivity_score),2) from ai_clean);

--- Q39 Using a CTE, find countries with at least 10 users whose average productivity is above the overallaverage.

with avg_prod as (
select user_id, country, productivity_score
from ai_clean
)

select country, count(user_id) as user_per_country
from avg_prod
where  productivity_score > (SELECT round(avg(productivity_score),2) from ai_clean)
group by country
having count(user_id) >= 10 
order by user_per_country DESC;

--- Q40 Correlated subquery: for each user type, count users who save more time per week than the average of their own user type.

select user_type, count(user_id) as cnt_usrs
from ai_clean
where user_type = 'Professional' and (time_saved_hours_per_week > (select round(avg(time_saved_hours_per_week),2)
									from ai_clean
									where user_type = 'Professional'
									))
or user_type = 'Student' and (time_saved_hours_per_week > (select round(avg(time_saved_hours_per_week),2)
									from ai_clean
									where user_type = 'Student'
									))
group by user_type

--- Q41 What is the average satisfaction of people who use the single most popular AI tool? Find the tool with a subquery.

select ai_tool, round(avg(satisfaction_score),2) as avg_satisfaction
from ai_clean
where ai_tool = (select ai_tool
				from ai_clean
				group by ai_tool
				ORDER by count(user_id) desc
				limit 1)
group by ai_tool

--- Q42 Using EXISTS , list the countries that have at least one user with a PhD.

select distinct country
from ai_clean a
where exists ( 
				select 1
				from ai_clean b
				where education_level = 'PhD' and a.country = b.country
				)