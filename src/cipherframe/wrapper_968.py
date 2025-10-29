DEFAULT_SCRYPT_R = 8
KEY_LEN = 32
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
SALT_LEN = 16
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
import hashlib
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
with self._lock:
    n = data[-1]
