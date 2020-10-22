
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

SALT_LEN = 16
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_P = 1
