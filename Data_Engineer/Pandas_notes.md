\# Pandas Notes



\## import pandas as pd



\## 1. Loading Data to pandas and taking a peek on the Data



`df = pd.read\_csv('filepath')`



\-- if we want to give a index at start of loading then



`df = pd.read\_csv('filename', index\_col='col\_name')`



\-- So, in jupyter the rows and cols are truncated so  if we want to get all the rows and cols then we have to use 



`pd.set\_option('display.max\_columns', specify col in int)`



`pd.set\_option('display.max\_rows', specify rows in int)



\-- After successfully loading data into pandas DataFrame then we want see the want that data consists. So, to see the above 5 rows in the data then we can use



`df.head()`



\-- if we want to specific no. of rows then use



`df.head(10)'



\-- The above command shows first 10 rows and for the last rows we can use



`df.tail()`



\-- If we want to know the number of rows and cols in data then use



`df.shape`



\-- If we want know about the table like col name and its dtype then we can use 



`df.info()`



\-- If we want to see what columns the data has then we can use 



`df.columns`



\-- Same like in dict, in pandas also we can use same syntax to see the specific column in df like



`df\['col\_name']`



\## 2. Use of loc and iloc in pandas



\-- The loc is used when we need the column or row by using its index then we can use the loc method 



\-- If we going with the index of cols or rows then we can use iloc method



\-- iloc ----> syntax df.iloc\[rows, column\_index] ---> rows can be list if we want multi rows,, same to columns



\-- loc -----> syntax df.loc\[rows, column\_names] ----> should be names to access



`df.loc\[\[0],\['Hobbyist']] # Single row and column`



`df.loc\[0:2,'Hobbyist':'Employment'] # with slicing`



`df.iloc\[\[1],\[2]] # Single row and column`



`df.iloc\[0:2,2:6] # with slicing`



\-- If we want to count by grouping the rows as distincts then we can use



`df\['Hobbyist'].value\_counts() # counts and groups the category`



\## 3. Indexing



\-- df.set\_index('Column name') ---> This is used for setting index rather than default o incremental values 



\-- df.set\_index('Column name', inplace=True) ---> Adding inplace makes the index permanent for future cells  



\-- df.index ---> gives indexes of dataframe



`df.set\_index('Respondent')`



`df.set\_index('Respondent', inplace=True) # Setting index for entire jupyter notebook`



`df.index` 



\-- By using above we can see index values of the table 



\-- To reset the index then we can use 



`df.reset\_index() # For temporary`



`df.reset\_index(inplace=True) # permanent index clean`



\## 4. Sorting the data



\-- To sort the data in ascending or descending in the pandas we use 



`schema\_df.sort\_index() # This makes the sort the rows by  index value ascending

schema\_df.sort\_index(ascending=False) # This in descending order`



\--- inplace= True makes permanent changes 



`schema\_df.sort\_index(ascending=True, inplace=True)`



\## 5. Filtering the Data



\-- This is like the where clause in sql language



\-- To do this we have to use comparison operators available in python



`df\['Hobbyist'] == 'Yes' # This gives True/False` 



\-- The above code gives only True/False not the real data. By using the filter we can filter the actual data



`df\[df\['Hobbyist'] == 'No'] # This gives only No values in Hobbyist`



\-- Now the actual data appears after filtering 



\-- To know how many rows are returned with that filter we can use 



`df\[df\['Hobbyist'] == 'No'].shape # Gives no. of columns with No`



\-- Another alternative to above command is that storing filter in a object reference and pass it to the filter makes code more readable like 



`filt = (df\['Hobbyist'] == 'No')

df.loc\[filt, 'Hobbyist'] # By using loc we can specify colums also it is more good.`



\-- \&(Ampersand) is like 'and' in sql and |(pipe) is like 'or' in sql



\-- To get the data opposite to filter then we can use \~(tilde) like



`df.loc\[\~filt, 'Hobbyist'] # using '\~' tild gives opposite of results it is like 'not' in sql`



\-- In filtering using loc or iloc gives more control on data



\-- For suppose if we want the data containing only in certain countries then we can use like 



`countries = \['United States', 'India', 'United Kingdom', 'Germany', 'Canada']

filt = df\['Country'].isin(countries) # 'in' in sql

df.loc\[filt, 'Country']`



\-- The .isin() method is like in operator in sql



\-- Another one, if we check and get data certain substring contains in that column or not 



`filt1 = df\['LanguageWorkedWith'].str.contains('Python', na=False)

df.loc\[filt1, 'LanguageWorkedWith']`



\-- The above is like 'like' operator in sql and 'na' is used to handle the null values (null in sql and NaN in python)

