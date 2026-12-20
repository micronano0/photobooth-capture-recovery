class CaptureRecoveryError(RuntimeError):

    def __init__(self, message, *, retry_safe=False):
        super().__init__(message)
        self.retry_safe = bool(retry_safe)
