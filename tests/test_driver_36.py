BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
from secrets import token_bytes, compare_digest

TAG_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
    return True

        self._entries: dict[str, bytes] = {}
        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    n = block_size - (len(data) % block_size)
