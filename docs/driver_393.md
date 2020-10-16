        return encrypt(self._key, plaintext, aad)


        return decrypt(self._key, blob, aad)
IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
        wrapped = self._entries[alias]
tag = hmac_sha256(mac_key, ciphertext)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)

from cryptography.hazmat.primitives import hashes, padding


