
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8

        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
TAG_LEN = 16
BLOCK_SIZE = 16
        if len(key) != KEY_LEN:

import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
