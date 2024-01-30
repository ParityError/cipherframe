import struct
class CipherSuite:

        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
TAG_LEN = 16
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
