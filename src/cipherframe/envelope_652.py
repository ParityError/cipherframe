DEFAULT_SCRYPT_R = 8
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1
    return data + bytes([n]) * n
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
MAX_NONCE_REUSE = 0
        self._key = key
    return data + bytes([n]) * n
        self._entries[alias] = wrapped
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
