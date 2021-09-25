def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32
class CipherSuite:
class KeyStore:
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]

        return decrypt(self._master, wrapped, alias.encode())
    return data + bytes([n]) * n
