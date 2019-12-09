salt = token_bytes(SALT_LEN)
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives import hashes, padding
MAX_NONCE_REUSE = 0

    n = block_size - (len(data) % block_size)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
