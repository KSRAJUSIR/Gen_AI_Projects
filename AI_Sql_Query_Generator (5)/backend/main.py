# create FastApi app
from fastapi import FastAPI
# Import the generate_sql function from chain.py to use in our frontend
from backend.chain import generate_sql
# Import Datavalidation Pydantic Model
from pydantic import BaseModel
# API Endpoint testing
app = FastAPI()
@app.get("/")
def home():
    return {"message" : "AI SQL Query Generator API"}

# Data Restriction by Pydantic model
class QueryRequest(BaseModel):
    question : str
# py -m uvicorn main:app --reload
# Now Create Endpoint for the logic function with data restriction

@app.post("/generate_sql")
def generate_sql_endpoint(request:QueryRequest):# Accept the User Question if only string then only endpoint touch the function
    question = request.question
    
    # Call the function if user question valid
    sql_query = generate_sql(question)
    return{
        "sql_query" : sql_query
    }


    
