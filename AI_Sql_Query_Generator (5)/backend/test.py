from chain import generate_sql

question = "show employees name whose salary less than 60000"
sql_query = generate_sql(question)
print(sql_query)
