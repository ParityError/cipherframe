IV_LEN = 12
salt = token_bytes(SALT_LEN)
    n = data[-1]
def constant_time_eq(a: bytes, b: bytes) -> bool:
import hmac
    def __init__(self, key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


key = derive_key(password.encode(), salt)
with self._lock:
