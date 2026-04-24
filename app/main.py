from fastapi import FastAPI
from contextlib import asynccontextmanager
import threading 

#from app.routes import eta, ranking
from app.brokers.rabbitmq.connection import init_rabbitmq
from app.brokers.rabbitmq.consumer import start_consumer 


@asynccontextmanager
async def lifespan(app: FastAPI):

    #  Startup
    print("Starting Intelligence Service...")

    init_rabbitmq()
    print("RabbitMQ initialized")

    # Start RabbitMQ consumer in background thread
    consumer_thread = threading.Thread(
        target=start_consumer,
        daemon=True
    )
    consumer_thread.start()

    print("RabbitMQ consumer started")

    yield

    # Shutdown
    print("Shutting down service...")


app = FastAPI(
    title="Intelligence Service",
    lifespan=lifespan
)

#app.include_router(eta.router, prefix="/eta")
#app.include_router(ranking.router, prefix="/ranking")


@app.get("/")
def health():
    return {"status": "intelligence service running"}