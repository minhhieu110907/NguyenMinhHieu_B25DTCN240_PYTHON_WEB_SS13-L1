from fastapi import FastAPI,Request
from fastapi.exceptions import RequestValidationError
from buildresponse import build_response
from database import engine,Base
from router import router
from exceptions import AppException


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)


@app.exception_handler(RequestValidationError)
def validation_exception_handle(request:Request,exc:RequestValidationError):
    return build_response(
        status_code=422,
        message="Validation Error",
        error=str(exc),
        data=None,
        path= request.url.path
    )

@app.exception_handler(AppException)
def app_exception_handle(request:Request,exc:AppException):
    return build_response(
        status_code=exc.status_code,
        message=exc.message,
        error=exc.error_code,
        data=None,
        path= request.url.path
    )

@app.exception_handler(Exception)
def global_exception_handle(request:Request,exc:Exception):
    return build_response(
    status_code=500,
    message="Internal Server Error",
    error="INTERNAL_SERVER_ERROR",
    data=None,
    path= request.url.path
)