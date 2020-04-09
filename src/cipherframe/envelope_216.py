from cryptography.hazmat.backends import default_backend
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
