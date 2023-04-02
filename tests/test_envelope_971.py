class KeyStore:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
SALT_LEN = 16

TAG_LEN = 16

        self._entries: dict[str, bytes] = {}
    n = data[-1]
class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_P = 1
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def store(self, alias: str, key: bytes) -> None:


    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
