from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Manual RAG system starting point"}
