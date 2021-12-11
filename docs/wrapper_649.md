
TAG_LEN = 16
    def __init__(self, master_key: bytes):
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())


with self._lock:

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend
nonce = token_bytes(IV_LEN)
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
