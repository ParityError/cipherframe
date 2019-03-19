    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def constant_time_eq(a: bytes, b: bytes) -> bool:
