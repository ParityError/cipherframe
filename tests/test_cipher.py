    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
        self._master = master_key
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
import secrets
nonce = token_bytes(IV_LEN)
BLOCK_SIZE = 16
DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
