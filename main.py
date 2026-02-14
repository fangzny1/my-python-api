from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"status": "online", "msg": "my update server"}


@app.get("/update")
def get_update():
    return {
        "version": "v1.4.0",
        "url": "https://github.com/fangzny1/Giantesswaltz_APP/releases/latest",
    }
