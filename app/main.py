"""Main entry point for FastAPI applicaction"""

# ========= Imports =================
## Global
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware


## Local
from app.lifespan import lifespan
from app.routers import post, user, auth, votes

app = FastAPI(lifespan=lifespan)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router, prefix="/posts", tags=["Posts"])
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(votes.router, prefix="/votes", tags=["Votes"])


@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <!DOCTYPE html>
    <html>
        <head>
            <title>Posts App Root Page</title>
            <style>
                body { font-family: serif; max-width: 1000px; margin: 100px auto; }
            </style>
        </head>
        <body>
            <h1 style="font-size:60px;">Posts App</h1>
            <p style="font-size:20px;">Welcome to a Simple Post App</p>
            <a href="/docs">View the API docs</a>
        </body>
    </html>
    """


"""
Legacy style below.
    The db.query(...) is the old way of doing things.
    The new way is to use db.execute(select...)
"""
# my_posts = [
#     {"title": "title of post1", "content": "content of post 1", "id": 1},
#     {"title": "favorite foods", "content": "I like pizza", "id": 2},
#     ]



# @app.get("/sqlalchemy")
# def test_posts(db: SessionDep):
#     posts = db.query(models.Post).all()
    
#     return {"data": posts}





    

