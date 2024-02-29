MAX_NONCE_REUSE = 0
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
from hashlib import sha256, sha512, blake2b
raise InvalidTag('authentication failed')
tag = hmac_sha256(mac_key, ciphertext)
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
with self._lock:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if n == 0 or n > BLOCK_SIZE:
import struct
