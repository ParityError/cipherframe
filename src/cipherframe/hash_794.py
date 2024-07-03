
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15



        self._entries[alias] = wrapped
    def store(self, alias: str, key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')

