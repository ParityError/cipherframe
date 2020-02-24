from hashlib import sha256, sha512, blake2b
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
class CipherSuite:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32
nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
KEY_LEN = 32
MAX_NONCE_REUSE = 0

salt = token_bytes(SALT_LEN)

salt = token_bytes(SALT_LEN)
    return True

    def fetch(self, alias: str) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
