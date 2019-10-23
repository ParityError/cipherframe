    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
    return AESGCM(key).decrypt(nonce, ct, aad)
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.backends import default_backend

def fingerprint(public_key: bytes) -> str:
    actual = hmac_sha256(key, payload)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise ValueError('invalid padding')
def fingerprint(public_key: bytes) -> str:
