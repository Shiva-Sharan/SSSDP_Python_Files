--- Q47 Show the top 3 users by time saved per week within each user type, using ROW_NUMBER().

select user_id from (select user_id, user_type, time_saved_hours_per_week,
row_number() over(partition by user_type order by time_saved_hours_per_week desc) as row_num
from ai_clean)t
where row_num = 1 or row_num = 2 or row_num = 3;

--- Q48 Rank the AI tools by number of users with RANK().

select ai_tool,
rank() over(order by cnt desc) as rnk
from (
select ai_tool, count(user_id) as cnt
from ai_clean
group by ai_tool
)t
order by rnk ;

--- Q49 Show each coder's productivity next to the average for their purpose, and the difference. Use OVER (PARTITION BY ...). First 8 rows by difference.AVG()

select ai_purpose, 
productivity_score, 
round(avg_prod,2), 
round(productivity_score - avg_prod,2) as avg_diff
from
(	select ai_purpose, productivity_score,
	avg(productivity_score) over(partition by ai_purpose) as avg_prod
	from ai_clean
)t
order by avg_diff desc
limit 8;

--- Q50 Challenge: for students and for professionals, find the most common AI purpose and what share of that group it represents.

select ai_purpose,
round((no_of_usrs/cast(total_usrs as numeric)) * 100, 2) as share
from
(
	select *,
	rank() over(partition by user_type order by no_of_usrs desc) as rnk
	from
	(
		select distinct user_type, ai_purpose,
		count(user_id) over(partition by ai_purpose, user_type) as no_of_usrs,
		count(user_id) over(partition by user_type) as total_usrs
		from ai_clean
	)t
)f
where rnk = 1
