def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
