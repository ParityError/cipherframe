    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives import hashes, padding
tag = hmac_sha256(mac_key, ciphertext)
    return compare_digest(a, b)
    return kdf.derive(password)


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
    return data + bytes([n]) * n

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
    if not compare_digest(actual, expected):

