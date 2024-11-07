    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        wrapped = self._entries[alias]
raise ValueError('nonce reuse detected')
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import hmac
DEFAULT_SCRYPT_N = 2 ** 15
    return True
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

class CipherSuite:
        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
