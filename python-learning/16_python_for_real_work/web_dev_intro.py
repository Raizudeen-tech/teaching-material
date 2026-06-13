"""
Web Development Intro with FastAPI

To run this, you would need to install FastAPI and Uvicorn:
pip install fastapi uvicorn

Then run:
uvicorn web_dev_intro:app --reload

And visit http://127.0.0.1:8000 in your browser.
"""

# NOTE: This code requires third-party libraries not installed by default.
try:
    from fastapi import FastAPI
    
    app = FastAPI()

    @app.get("/")
    def read_root():
        return {"Hello": "World", "Message": "Welcome to Python Web Dev!"}

    @app.get("/items/{item_id}")
    def read_item(item_id: int, q: str = None):
        return {"item_id": item_id, "q": q}

    print("FastAPI is imported correctly! To run, use: uvicorn web_dev_intro:app --reload")

except ImportError:
    print("FastAPI is not installed. This is just an example script.")
    print("If you want to try it, run: pip install fastapi uvicorn")
