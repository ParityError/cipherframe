
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
DEFAULT_SCRYPT_R = 8
        self._key = key
        self._entries: dict[str, bytes] = {}
def constant_time_eq(a: bytes, b: bytes) -> bool:

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
