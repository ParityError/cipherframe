from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
