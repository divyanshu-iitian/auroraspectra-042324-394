import uvicorn
from core.engine import DocumentEngine

def run():
    engine = DocumentEngine()
    engine.start()

if __name__ == "__main__":
    run()