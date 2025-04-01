        raise ValueError('invalid padding')
    nonce = token_bytes(IV_LEN)
class CipherSuite:

        self._entries[alias] = wrapped
        self.store(alias, new_key)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def pkcs7_unpad(data: bytes) -> bytes:
MAX_NONCE_REUSE = 0
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return kdf.derive(password)
IV_LEN = 12
