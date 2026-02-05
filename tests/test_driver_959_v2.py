
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')
    nonce = token_bytes(IV_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
