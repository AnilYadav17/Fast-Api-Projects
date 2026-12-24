from fastapi import Request
from fastapi.responses import JSONResponse
from Exceptions.exceptions import UserAlreadyExistsException,UserNotFoundException


def user_already_exists_handler(
    request: Request,
    exc: UserAlreadyExistsException
    ):
    return JSONResponse(
        status_code=409,
        content={
            "detail" : f"{exc.username} already exists"
        }
    )

