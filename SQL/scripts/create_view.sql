/*
Q37 Put all the cleaning together: 
create a view ai_clean that removes duplicate rows, converts the number columns and standardises gender, country, education and tool names. 
Then count its rows.
Questions 38–50 use this view, so run it first.
*/

CREATE OR REPLACE VIEW ai_clean AS

select distinct
user_id,

cast(
	trim(
		replace(lower(age), 'yrs', '')
		) 
	as int) as age,
	
case 
	WHEN trim(upper(gender)) in ('MALE', 'M') then 'Male'
	WHEN trim(upper(gender)) in ('FEMALE', 'F') then 'Female'
	WHEN trim(upper(gender)) = 'NON-BINARY' or gender is null then 'Unknown'
else 'Other'
end as gender,

case 
	WHEN lower(trim(country)) in ('united states', 'united states of america') then 'United States'
	when country is null then 'Unknown'
	else initcap(trim(country))
end as country,

user_type,

case
	when lower(TRIM(education_level)) in ('hs', 'high school') then 'High School'
	when lower(TRIM(education_level)) in ('bachelors', 'bachelor''s', 'bachelor''s degree', 'ba/bsc') then 'Bachelor''s Degree'
	when lower(TRIM(education_level)) in ('undergrad', 'undergraduate') then 'Under Graduate'
	when lower(TRIM(education_level)) in ('master''s degree', 'ma/msc', 'master''s', 'masters') then 'Master''s Degree'
	when lower(TRIM(education_level)) in ('ph.d.', 'phd') then 'PhD'
	when education_level is null then 'Unknown'
	else initcap(trim(education_level))
end as education_level,

coalesce(profession, 'Unknown') as profession,
cast(
trim(
	replace(
		replace(monthly_income, '$', ''),',', ''
			)
	) 
as int)
as monthly_income,

case 
	when upper(trim(ai_tool)) in ('CHAT GPT', 'CHATGPT') then 'ChatGPT'
	when upper(trim(ai_tool)) in ('CLAUDE') then 'Claude'
	when upper(trim(ai_tool)) in ('COPILOT','MICROSOFT COPILOT') THEN 'Microsoft Copilot'
	when upper(trim(ai_tool)) in ('DEEPSEEK') THEN 'DeepSeek'
	when upper(trim(ai_tool)) in ('GEMINI', 'GOOGLE GEMINI') THEN 'Google Gemini'
	when upper(trim(ai_tool)) in ('GRAMMARLY') THEN 'Grammarly'
	when upper(trim(ai_tool)) in ('META AI') THEN 'Meta AI'
	when upper(trim(ai_tool)) in ('PERPLEXITY AI') THEN 'Perplexity AI'
	when ai_tool is null then 'Unknown'
	else INITCAP(trim(ai_tool))
end as ai_tool,

case when ai_purpose is null then 'Unknown'
else trim(ai_purpose) 
end as ai_purpose,

coalesce(
cast(
	trim(
		replace(upper(AI_Usage_Hours_Per_Day), 'HRS', '')
		) 
	as numeric),0
		) as AI_Usage_Hours_Per_Day,
		
case 
	when tasks_performed is null then 'Unknown'
	else trim(tasks_performed)
end as tasks_performed,

CAST(
    CASE
        WHEN monthly_ai_cost IS NULL OR TRIM(monthly_ai_cost) = '' THEN '0'
        ELSE REPLACE(TRIM(monthly_ai_cost), '$', '')
    END AS INT
) AS monthly_ai_cost,

coalesce(productivity_score, 0) as productivity_score,

coalesce(accuracy_rating, 0) as accuracy_rating,

coalesce(satisfaction_score, 0) as satisfaction_score,

case
when satisfaction_score between 1 and 4 then 'Low'
when satisfaction_score between 5 and 7 then 'Medium'
when satisfaction_score between 8 and 10 then 'High'
end as satisfaction,

coalesce(
cast(
	trim(
		replace(upper(time_saved_hours_per_week), 'HRS', '')
		) 
	as numeric),0
		) as time_saved_hours_per_week,
		
coalesce(
cast(
	trim(
		replace(upper(work_or_study_hours_per_day), 'HRS', '')
		) 
	as numeric),0
		) as work_or_study_hours_per_day,
		
case 
	when would_recommend is null then 'Unknown'
	else would_recommend
end as would_recommend

from ai_usage;