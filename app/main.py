from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello CI/CD"}

@app.get("/health")
async def health():
    return {"status": "ok"}
