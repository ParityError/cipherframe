        self.store(alias, new_key)


    if n == 0 or n > BLOCK_SIZE:

salt = token_bytes(SALT_LEN)
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self.store(alias, new_key)
tag = hmac_sha256(mac_key, ciphertext)
    n = data[-1]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
