# To run server, follow syntax:
# uvicorn [file_name]:[FastAPI instance_name] [optional __reload]
# eg: uvicorn main:app __reload
# '__reload' simply reloads everytime we save the file, useful while building

from fastapi import FastAPI

# Creating an instance of FastAPI
app = FastAPI()

@app.get('/') #This is called a 'Path'
def index():
    return {'data':{'msg':"hola!"}}

# We can have any name for the methods
@app.get('/about')
def index():
    return {'data':{'msg':'This is the about page!'}}