# ChatGroq is a langchain integration that allow model to Interact with the Llama model
"""from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()

# Creating the llm object
llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

# Now connect our sql_prompt in prompt.py to llm in chain.py
from prompt import sql_prompt
# Connection using chain
chain = sql_prompt | llm # LCEL Process

# chain is created,but how can we use that chain..? by writing a function
def generate_sql(schema,question):
    response = chain.invoke(
        {
            "schema" : schema,
            "question" : question
        }
    )
    return response.content

# communicate with the schema by using Langchain SqlDatabase
from langchain_community.utilities import SQLDatabase
# How to read the DB data by creating an object
db = SQLDatabase.from_uri(
    "sqlite:///data/company.db"  #Langchain connected to db
)

# Connection is completed by how can langchain read the schema
schema = db.get_table_info()"""

# Import ChatGroq, which is the LangChain wrapper used to communicate
# with Groq-hosted Llama models.
from langchain_groq import ChatGroq

# Used to load environment variables from the .env file.
from dotenv import load_dotenv

# Used to access environment variables like GROQ_API_KEY.
import os

# Load variables from the .env file into the Python environment.
load_dotenv()


# Create the LLM object that will generate SQL queries.
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)


# Import the PromptTemplate defined in prompt.py.
from backend.prompt import sql_prompt


# Connect PromptTemplate and LLM using LCEL (LangChain Expression Language).
# Output of PromptTemplate becomes input to the LLM.
chain = sql_prompt | llm


# Import SQLDatabase utility to communicate with relational databases.
from langchain_community.utilities import SQLDatabase


# Create a database object that connects LangChain with company.db.
db = SQLDatabase.from_uri(
    "sqlite:///data/company.db"
)


# Create a reusable function that converts natural language into SQL.
def generate_sql(question):

    # Read metadata (schema) from company.db.
    # This includes table names, columns, and data types.
    schema = db.get_table_info()

    # Execute the chain by providing schema and user question.
    response = chain.invoke(
        {
            "schema": schema,
            "question": question
        }
    )

    # Extract the actual SQL query from the AIMessage object.
    return response.content
