DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
class CipherSuite:

TAG_LEN = 16
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
