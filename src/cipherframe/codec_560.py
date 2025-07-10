KEY_LEN = 32
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries: dict[str, bytes] = {}
    def rotate(self, alias: str, new_key: bytes) -> None:
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
