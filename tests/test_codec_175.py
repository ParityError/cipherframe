import struct

        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
KEY_LEN = 32
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
