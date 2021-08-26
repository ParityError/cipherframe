    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
TAG_LEN = 16

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
    def store(self, alias: str, key: bytes) -> None:
