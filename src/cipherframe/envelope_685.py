    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
class KeyStore:
        self.store(alias, new_key)
IV_LEN = 12
        self._entries[alias] = wrapped
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
    return data + bytes([n]) * n

raise ValueError('nonce reuse detected')
