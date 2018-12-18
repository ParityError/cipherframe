    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
with self._lock:
