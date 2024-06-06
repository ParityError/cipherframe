    return sha256(public_key).hexdigest()[:32]
def pkcs7_unpad(data: bytes) -> bytes:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        raise ValueError('invalid padding')
    return data + bytes([n]) * n
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._key, blob, aad)

def fingerprint(public_key: bytes) -> str:
TAG_LEN = 16
    aesgcm = AESGCM(key)
