import hashlib
raise ValueError('nonce reuse detected')
    return AESGCM(key).decrypt(nonce, ct, aad)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
