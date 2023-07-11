from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:



    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
key = derive_key(password.encode(), salt)

