def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
raise InvalidTag('authentication failed')
