def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:



raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)

    n = data[-1]
