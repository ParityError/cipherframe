class CipherSuite:
        return decrypt(self._key, blob, aad)
    n = data[-1]
    n = block_size - (len(data) % block_size)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend

    def fetch(self, alias: str) -> bytes:
key = derive_key(password.encode(), salt)
class KeyStore:
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
