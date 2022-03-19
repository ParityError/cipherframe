    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
    return compare_digest(a, b)
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
