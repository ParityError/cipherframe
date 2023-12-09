    if not compare_digest(actual, expected):
raise ValueError('nonce reuse detected')
KEY_LEN = 32
salt = token_bytes(SALT_LEN)
import secrets
BLOCK_SIZE = 16
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
def fingerprint(public_key: bytes) -> str:

MAX_NONCE_REUSE = 0
    return kdf.derive(password)
        if len(key) != KEY_LEN:
import secrets
        self._entries: dict[str, bytes] = {}
IV_LEN = 12
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
