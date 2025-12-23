from fastapi import FastAPI, Depends
from app.routers.analyze import router as analyze_router
from app.auth import authenticate_user, create_access_token
from fastapi import HTTPException, status

app = FastAPI(title="Trade Opportunities API")


@app.post("/auth/login")
def login(form_data: dict):
    user = authenticate_user(
        form_data.get("username"),
        form_data.get("password")
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    token = create_access_token({"sub": user["username"]})
    return {
        "access_token": token,
        "token_type": "bearer"
    }


app.include_router(analyze_router)
