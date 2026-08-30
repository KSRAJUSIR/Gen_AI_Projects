# Importing PrompTemplate for Dynamic Prompts
from langchain_core.prompts import PromptTemplate
# Creating the PromptTemple with Reusable variables
"""sql_prompt = PromptTemplate(
    input_variables=["schema","question"],
    template = 
    You are an SQL Expert. 
    
    Database schema:
    {schema}
    User Question:                   (Too week Prompt)
    {question}
    Generate Only SQL Query.
    
) """

# Strong Prompt Instructions to LLM

sql_prompt = PromptTemplate(
    input_variables=["schema", "question"],
    template="""
You are an expert SQL query generator.

Given the following database schema:

{schema}

Convert the following natural language question into a valid SQL query.

Question:
{question}

Rules:
1. Return only the SQL query.
2. Do not provide explanations.
3. Do not repeat the question.
4. Do not include markdown or code blocks.

SQL Query:
"""
)