def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0

        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib

from cryptography.hazmat.primitives import hashes, padding
    return AESGCM(key).decrypt(nonce, ct, aad)
salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_N = 2 ** 15

IV_LEN = 12
    def fetch(self, alias: str) -> bytes:
