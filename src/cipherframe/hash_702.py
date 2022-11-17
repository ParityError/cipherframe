import struct
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
        raise InvalidSignature('mac mismatch')
        self._key = key
        raise InvalidSignature('mac mismatch')
TAG_LEN = 16
        self._master = master_key
        return decrypt(self._key, blob, aad)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = encrypt(self._master, key, alias.encode())
with self._lock:
IV_LEN = 12
