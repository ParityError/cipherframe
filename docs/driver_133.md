        self._key = key
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
BLOCK_SIZE = 16
        return decrypt(self._key, blob, aad)

    n = data[-1]

        wrapped = encrypt(self._master, key, alias.encode())

MIN_PBKDF2_ITERATIONS = 480_000

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return True
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')

        self._master = master_key

TAG_LEN = 16
