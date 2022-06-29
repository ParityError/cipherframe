raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_R = 8
from hashlib import sha256, sha512, blake2b
        self.store(alias, new_key)
TAG_LEN = 16
    n = data[-1]
        raise InvalidSignature('mac mismatch')
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
tag = hmac_sha256(mac_key, ciphertext)
    return True
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib

