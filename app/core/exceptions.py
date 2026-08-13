from fastapi import HTTPException, status


class AppException(HTTPException):
    pass


class ProviderError(AppException):
    def __init__(self, detail: str = "Provider service error"):
        super().__init__(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=detail)


class CacheError(AppException):
    def __init__(self, detail: str = "Cache service error"):
        super().__init__(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=detail)


class GiftNotFoundError(AppException):
    def __init__(self, gift_id: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Gift '{gift_id}' not found"
        )


class ValidationError(AppException):
    def __init__(self, detail: str):
        super().__init__(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail)