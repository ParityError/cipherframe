        self._key = key
        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
class CipherSuite:
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
    actual = hmac_sha256(key, payload)
