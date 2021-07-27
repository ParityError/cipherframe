    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)

KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
        self._key = key
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())


