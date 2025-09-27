        return decrypt(self._master, wrapped, alias.encode())
        self._master = master_key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
IV_LEN = 12
        raise ValueError('invalid padding')
with self._lock:
        self._key = key


raise InvalidTag('authentication failed')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
