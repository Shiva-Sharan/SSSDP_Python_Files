--- Q30 Label each user's satisfaction as Low (1–4), Medium (5–7) or High (8–10) and count each label.
select satisfaction_score,
case
when satisfaction_score between 1 and 4 then 'Low'
when satisfaction_score between 5 and 7 then 'Medium'
when satisfaction_score between 8 and 10 then 'High'
end as satisfaction
from ai_usage;

--- Q31 Count users per AI_Tool , showing Not given instead of NULL.

select 
count(*) as cnt,
case 
	when ai_tool is null then 'Not given'
	else ai_tool
end as ai_tool
from ai_usage
group by ai_tool
order by cnt desc;

--- Q32 Group the Gender values after converting them to upper case and trimming spaces. How many groups remain?

select trim(upper(gender)) as gndr,
count(trim(upper(gender)))
from ai_usage
group by trim(upper(gender));
--- Ans) There are 7 groups still remain.

--- Q33 Standardise Gender into exactly four values: Male, Female, Other, Unknown. Count each.

select 
case 
	WHEN trim(upper(gender)) in ('MALE', 'M') then 'Male'
	WHEN trim(upper(gender)) in ('FEMALE', 'F') then 'Female'
	WHEN trim(upper(gender)) = 'NON-BINARY' or gender is null then 'Unknown'
else 'Other'
end as gender
from ai_usage;

--- Q34 ChatGPT is written as ChatGPT , chatgpt , users per tool.Chat GPT and Chatgpt . Clean the tool names and count

select 
case 
	when upper(trim(ai_tool)) in ('CHAT GPT', 'CHATGPT') then 'Chatgpt'
	when ai_tool is null then 'Unknown'
	else INITCAP(trim(ai_tool))
end as ai_tool
from ai_usage;


--- Q35 Monthly_AI_Cost mixes 20 and per User_Type .$20 . Convert it to a number and find the average monthly AI spend

select avg(monthly_ai_cost) as avg_ai_spent from
(SELECT 
cast(case 
	when left(monthly_ai_cost, 1) = '$' then right(monthly_ai_cost, length(monthly_ai_cost)-1)
	when (monthly_ai_cost) is null or monthly_ai_cost = '' then '0'
	else monthly_ai_cost
end as int) as monthly_ai_cost
from ai_usage)t;	


--- Q36 AI_Usage_Hours_Per_Day sometimes ends in hrs . Convert it to a number and show the 5 heaviestusers. Is any value impossible?

select 
coalesce(
cast(
	trim(
		replace(upper(AI_Usage_Hours_Per_Day), 'HRS', '')
		) 
	as numeric),0
		) as AI_Usage_Hours_Per_Day1
from ai_usage
order by AI_Usage_Hours_Per_Day1 desc

--- Ans) There is no value more than 24 hrs.



