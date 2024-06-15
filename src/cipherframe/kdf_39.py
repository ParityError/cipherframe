import hashlib
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        if len(key) != KEY_LEN:
nonce = token_bytes(IV_LEN)
class KeyStore:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)

import secrets
