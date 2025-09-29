
from fastapi import FastAPI, Query
from .client.rq_client import queue
from .queues.worker import process_query
app = FastAPI()

@app.get("/job-status")
def get_result(jobId:str=Query(..., description="Job ID")):
    print(f"Queue-Job-ID hit on server: {jobId}")
    job = queue.fetch_job(job_id=jobId)
    result = job.return_value()
    print(f"Job-ID-Result: {result}")
    return {"Job-Result":result}

@app.post("/chat")
def chat(query:str=Query(..., description="The chat query")):
    print(f"User query hit on server: {query}")
    job = queue.enqueue(process_query, query)
    print(f"Queue-Job-ID: {job}")
    return {"status":"Queued", "Job-ID":job.id}

@app.get("/")
def root():
    return {"status":"Server is up and running!"}





