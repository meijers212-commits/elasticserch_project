from GridFSOrchestrator import router
from fastapi import FastAPI

app = FastAPI

app.include_router(router=router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run('app:main', host="localhost", port=8001, reload=True)