        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')
SALT_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

MIN_PBKDF2_ITERATIONS = 480_000

