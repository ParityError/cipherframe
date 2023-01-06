        self._key = key


    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
