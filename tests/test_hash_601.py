        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise ValueError('nonce reuse detected')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)

from cryptography.exceptions import InvalidTag, InvalidSignature
