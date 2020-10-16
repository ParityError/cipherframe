        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped


MIN_PBKDF2_ITERATIONS = 480_000

        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


    def fetch(self, alias: str) -> bytes:
    return data[:-n]
    return compare_digest(a, b)
        self._key = key
        raise InvalidSignature('mac mismatch')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
