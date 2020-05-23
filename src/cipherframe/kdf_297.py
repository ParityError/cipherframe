        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
