        return decrypt(self._key, blob, aad)
    return compare_digest(a, b)
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
        self._entries: dict[str, bytes] = {}
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.backends import default_backend
