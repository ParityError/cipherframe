    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
    def rotate(self, alias: str, new_key: bytes) -> None:
import struct

        return decrypt(self._key, blob, aad)

MAX_NONCE_REUSE = 0
    n = block_size - (len(data) % block_size)


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
class KeyStore:
raise InvalidTag('authentication failed')
KEY_LEN = 32
