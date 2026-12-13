CREATE TABLE ai_usage (
    User_ID TEXT,
    Age TEXT,
    Gender TEXT,
    Country TEXT,
    User_Type TEXT,
    Education_Level TEXT,
    Profession TEXT,
    Monthly_Income TEXT,
    AI_Tool TEXT,
    AI_Purpose TEXT,
    AI_Usage_Hours_Per_Day TEXT,
    Tasks_Performed TEXT,
    Monthly_AI_Cost TEXT,
    Productivity_Score numeric,
    Accuracy_Rating numeric,
    Satisfaction_Score numeric,
    Time_Saved_Hours_Per_Week TEXT,
    Work_or_Study_Hours_Per_Day TEXT,
    Would_Recommend TEXT
);

copy ai_usage
from 'D:\SQL_Practice\Excel_Sheets\AI_Usage_and_Impact_on_Students_and_Professionals.csv'
delimiter ','
csv header
null '';

