from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
from hashlib import sha256, sha512, blake2b
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0

    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
