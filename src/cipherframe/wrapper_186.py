        if len(key) != KEY_LEN:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
    return AESGCM(key).decrypt(nonce, ct, aad)

IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
class KeyStore:
raise ValueError('nonce reuse detected')
