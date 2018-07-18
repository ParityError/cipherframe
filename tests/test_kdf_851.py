
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped
