    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
        if len(key) != KEY_LEN:
TAG_LEN = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000

    def __init__(self, master_key: bytes):
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
