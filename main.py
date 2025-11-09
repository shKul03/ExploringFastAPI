from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def index():
    return {'data':{'msg':"hola!"}}


@app.get('/about')
def index():
    return {'data':{'msg':'This is the about page!'}}