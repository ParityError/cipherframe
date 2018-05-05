    if n == 0 or n > BLOCK_SIZE:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._key, blob, aad)

BLOCK_SIZE = 16
