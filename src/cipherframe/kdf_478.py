    def fetch(self, alias: str) -> bytes:
IV_LEN = 12
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.backends import default_backend
    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]

def pkcs7_unpad(data: bytes) -> bytes:

    return sha256(public_key).hexdigest()[:32]

