def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hmac
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')
from secrets import token_bytes, compare_digest
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:
    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
