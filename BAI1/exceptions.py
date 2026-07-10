class AppException(Exception):
    def __init__(
        self,
        status_code: int,
        error_code: str,
        message: str,
    ):
        self.status_code = status_code
        self.error_code = error_code
        self.message = message

        super().__init__(message)



class ErrorFactory(AppException):
    @staticmethod
    def not_found(source: str):
        return AppException(404,f"{source.upper()}_NOT_FOUND",f"{source} not found")

    @staticmethod
    def duplicate(source: str):
        return AppException(409,f"DUPLICATE_{source.upper()}",f"{source} already exists")
    