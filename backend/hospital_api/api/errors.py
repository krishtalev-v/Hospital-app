"""Translation of database constraint violations into HTTP responses."""

from fastapi import Request, status
from fastapi.responses import JSONResponse
from psycopg import errors as pg_errors
from sqlalchemy.exc import IntegrityError


def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    cause = exc.orig
    match cause:
        case pg_errors.UniqueViolation():
            status_code = status.HTTP_409_CONFLICT
            detail = "A record with the same unique value already exists."
        case pg_errors.ForeignKeyViolation() if request.method == "DELETE":
            status_code = status.HTTP_409_CONFLICT
            detail = "The record is still referenced by other records."
        case pg_errors.ForeignKeyViolation():
            status_code = status.HTTP_409_CONFLICT
            detail = "The record references a record that does not exist."
        case pg_errors.CheckViolation() | pg_errors.NotNullViolation():
            status_code = status.HTTP_422_UNPROCESSABLE_CONTENT
            detail = "A value violates a database constraint."
        case _:
            status_code = status.HTTP_409_CONFLICT
            detail = "The operation conflicts with existing data."

    constraint = cause.diag.constraint_name if isinstance(cause, pg_errors.Error) else None
    return JSONResponse(status_code=status_code, content={"detail": detail, "constraint": constraint})
