        wrapped = encrypt(self._master, key, alias.encode())
        raise ValueError('invalid padding')
    n = data[-1]
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)

TAG_LEN = 16
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)
class CipherSuite:
    if not compare_digest(actual, expected):
