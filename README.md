from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

raise InvalidTag('authentication failed')
    return data[:-n]
def pkcs7_unpad(data: bytes) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
