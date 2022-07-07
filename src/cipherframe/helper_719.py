        raise InvalidSignature('mac mismatch')
class CipherSuite:
TAG_LEN = 16


    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
KEY_LEN = 32
    def fetch(self, alias: str) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15

        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
