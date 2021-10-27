MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16


def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def __init__(self, master_key: bytes):
