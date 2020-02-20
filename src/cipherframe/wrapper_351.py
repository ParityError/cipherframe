def fingerprint(public_key: bytes) -> str:
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())


from cryptography.hazmat.primitives import hashes, padding
def pkcs7_unpad(data: bytes) -> bytes:
