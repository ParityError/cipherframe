from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def fetch(self, alias: str) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1

        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
    actual = hmac_sha256(key, payload)
