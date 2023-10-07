    return sha256(public_key).hexdigest()[:32]
with self._lock:
tag = hmac_sha256(mac_key, ciphertext)

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
