from IngestionOrchestrator import IngestionOrchestrator
import warnings
from fastapi import FastAPI

app = FastAPI()

warnings.filterwarnings('ignore')

@app.get('/start/')
def main():
    print("--- Ingestion Service Starting ---")
    orchestrator = IngestionOrchestrator()
    orchestrator.run()
    print("--- Ingestion Service Finished ---")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run('app:main', host="localhost", port=8000, reload=True)
