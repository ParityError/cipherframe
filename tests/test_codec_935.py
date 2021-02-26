SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}


        wrapped = self._entries[alias]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
