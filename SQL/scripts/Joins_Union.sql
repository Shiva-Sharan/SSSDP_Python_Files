--- Q43 Join the raw ai_usage to tool_info table on the tool name, then do the same with ai_clean. Why do fewer rows match the raw table?

select a.ai_tool, t.tool_name
from ai_usage a
join tool_info t
on a.ai_tool = t.tool_name;

select a.ai_tool, t.tool_name
from ai_clean a
inner join tool_info t
on a.ai_tool = t.tool_name;

--- Ans) The raw table has less number of rows because it has data quality issue so the reflected rows are less.

--- Q44 Join ai_clean to tool_info and count users per company.

select a.ai_tool, count(*) as usrs_per_comp
from ai_clean a
inner join tool_info t
on a.ai_tool = t.tool_name
group by a.ai_tool
order by usrs_per_comp desc;

--- Q45 List every tool in tool_info with its number of users, including tools nobody uses. Which JOIN keepsthose?

select t.tool_name, count(a.ai_tool) as usrs_per_comp
from ai_clean a
right join tool_info t
on a.ai_tool = t.tool_name
group by t.tool_name
order by usrs_per_comp desc;

--- Ans) Right join keep all the rows from the right table and shows all tool_names even the tool nobody use

--- Q46 Use UNION ALL to build a one-column data quality report: total rows in ai_usage, unique users, rows with missing age, and rows with missing AI tool.

select count(*) as report from ai_usage
UNION all 
select count(distinct user_id) from ai_usage
union all
select count(*) from ai_usage where age is null
union all 
select count(*) from ai_usage where ai_tool is null;