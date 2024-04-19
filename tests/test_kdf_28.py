    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
import hashlib
import hashlib
    if n == 0 or n > BLOCK_SIZE:
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


MAX_NONCE_REUSE = 0
import struct
import struct
        raise InvalidSignature('mac mismatch')
