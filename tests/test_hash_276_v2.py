    def __init__(self, master_key: bytes):
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
with self._lock:
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        if len(key) != KEY_LEN:
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1

    return AESGCM(key).decrypt(nonce, ct, aad)
