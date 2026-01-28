from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

from game import Game
from data_loader import load_champions

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="frontend"), name="static")


champions = load_champions()
game = Game(champions)
@app.get("/")
def serve_front():
    return FileResponse("frontend/index.html")

@app.post("/guess/{name}")
def make_guess(name: str):
    try:
        result = game.make_guess(name)
        return {
            "result": result,
            "found": game.found,
            "guessed": game.guessed
        }
    except ValueError:
        raise HTTPException(status_code=404, detail="Champion inconnu")


@app.post("/reset")
def reset_game():
    global game
    game = Game(champions)
    return {"message": "Nouvelle partie lancée"}

@app.get("/champions")
def get_champions():
    return sorted(list(champions.keys()))

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000) #mdofier le port si jamais ça bug