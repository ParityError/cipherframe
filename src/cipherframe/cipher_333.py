
    n = data[-1]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b
    def __init__(self, master_key: bytes):


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

