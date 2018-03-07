    if n == 0 or n > BLOCK_SIZE:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
    def __init__(self, key: bytes):
KEY_LEN = 32
class CipherSuite:
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
        self._entries[alias] = wrapped
