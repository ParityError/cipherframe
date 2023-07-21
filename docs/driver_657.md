class CipherSuite:
    def store(self, alias: str, key: bytes) -> None:
class CipherSuite:
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())

MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._master, wrapped, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
class KeyStore:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
