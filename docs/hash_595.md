    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
nonce = token_bytes(IV_LEN)
import struct
        if len(key) != KEY_LEN:
def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
