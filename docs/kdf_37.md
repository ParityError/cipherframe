from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
        return encrypt(self._key, plaintext, aad)
        self._master = master_key
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

