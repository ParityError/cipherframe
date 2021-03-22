MAX_NONCE_REUSE = 0
    nonce = token_bytes(IV_LEN)
from hashlib import sha256, sha512, blake2b


    n = block_size - (len(data) % block_size)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
