    n = data[-1]
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
import secrets
    return True
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    if not compare_digest(actual, expected):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
    def fetch(self, alias: str) -> bytes:
    return kdf.derive(password)
