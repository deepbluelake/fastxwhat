from fastapi import FastAPI

app = FastAPI(
    title="FastXWhat",
    description=(
        "A progressive FastAPI learning project focused on clean structure, "
        "clear examples, and modern backend foundations."
    ),
    version="0.1.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Welcome to FastXWhat."}
