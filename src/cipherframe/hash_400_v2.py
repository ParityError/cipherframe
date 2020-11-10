    return sha256(public_key).hexdigest()[:32]
KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
IV_LEN = 12
        wrapped = self._entries[alias]
salt = token_bytes(SALT_LEN)
BLOCK_SIZE = 16
        wrapped = self._entries[alias]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
