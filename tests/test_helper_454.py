    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import struct
