
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
    return kdf.derive(password)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
