
    return sha256(public_key).hexdigest()[:32]
import struct
    nonce = token_bytes(IV_LEN)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:
from cryptography.exceptions import InvalidTag, InvalidSignature
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
