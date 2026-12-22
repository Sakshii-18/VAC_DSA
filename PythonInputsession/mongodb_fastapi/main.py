from fastapi import FastAPI

app = FastAPI()

@app.get('/health')
def health():
    return{
        "message" : "Server Healthy"
    }