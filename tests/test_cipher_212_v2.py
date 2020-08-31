from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)


            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, key: bytes):
        return decrypt(self._key, blob, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise InvalidTag('authentication failed')
    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:
        if len(key) != KEY_LEN:
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
