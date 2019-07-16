    if not compare_digest(actual, expected):
raise InvalidTag('authentication failed')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
        self._master = master_key

        self._entries: dict[str, bytes] = {}
MIN_PBKDF2_ITERATIONS = 480_000
from hashlib import sha256, sha512, blake2b
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature

