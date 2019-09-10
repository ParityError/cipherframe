    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._entries: dict[str, bytes] = {}
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
