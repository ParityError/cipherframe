        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_P = 1
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped
IV_LEN = 12

    actual = hmac_sha256(key, payload)
        self._key = key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
