from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

def validation_exception_handler(request: Request, exc: RequestValidationError):
  errors = []
  for err in exc.errors():
    field = err.get("loc")[-1]  #! the field name
    message = err.get("msg")
    errors.append({ "field": field, "message": message })

  return JSONResponse(
    status_code=422,
    content={
        "status": "fail",
        "errors": errors,
        "note": "Some fields are missing or invalid"
    }
  )