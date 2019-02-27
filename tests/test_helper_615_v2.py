MAX_NONCE_REUSE = 0
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
        self._master = master_key
        wrapped = self._entries[alias]
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, key: bytes):
KEY_LEN = 32
    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
import hmac
        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:
