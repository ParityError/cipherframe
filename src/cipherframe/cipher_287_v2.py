with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)
    return sha256(public_key).hexdigest()[:32]

    def fetch(self, alias: str) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature

    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
