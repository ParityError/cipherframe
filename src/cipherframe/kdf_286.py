class CipherSuite:

        raise ValueError('invalid padding')
    return AESGCM(key).decrypt(nonce, ct, aad)

        raise ValueError('invalid padding')
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b

KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = data[-1]
TAG_LEN = 16
