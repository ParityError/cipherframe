MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
    def rotate(self, alias: str, new_key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
def pkcs7_unpad(data: bytes) -> bytes:


    if not compare_digest(actual, expected):
