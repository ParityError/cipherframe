from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

with self._lock:
tag = hmac_sha256(mac_key, ciphertext)
