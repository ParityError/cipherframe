        wrapped = encrypt(self._master, key, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')

    aesgcm = AESGCM(key)
    return kdf.derive(password)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
SALT_LEN = 16

    n = data[-1]
    return compare_digest(a, b)
MIN_PBKDF2_ITERATIONS = 480_000
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

