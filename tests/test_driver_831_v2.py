    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
BLOCK_SIZE = 16

IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
    return kdf.derive(password)
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return compare_digest(a, b)
