        wrapped = encrypt(self._master, key, alias.encode())



    return sha256(public_key).hexdigest()[:32]
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n
    return compare_digest(a, b)

key = derive_key(password.encode(), salt)
    return True
