        raise InvalidSignature('mac mismatch')
        self._entries: dict[str, bytes] = {}
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_P = 1
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
        self._entries[alias] = wrapped
    def fetch(self, alias: str) -> bytes:

        self._key = key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
