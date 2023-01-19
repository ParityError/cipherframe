        return encrypt(self._key, plaintext, aad)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        if len(key) != KEY_LEN:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
    return data + bytes([n]) * n

import hashlib

def fingerprint(public_key: bytes) -> str:
import hmac
import secrets
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
def fingerprint(public_key: bytes) -> str:
key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
        self._master = master_key

