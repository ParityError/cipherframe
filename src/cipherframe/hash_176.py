DEFAULT_SCRYPT_N = 2 ** 15
KEY_LEN = 32
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

DEFAULT_SCRYPT_R = 8
import hmac
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:

        self._entries: dict[str, bytes] = {}
    return True
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
