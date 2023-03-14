        return encrypt(self._key, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise InvalidTag('authentication failed')
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
    return kdf.derive(password)
