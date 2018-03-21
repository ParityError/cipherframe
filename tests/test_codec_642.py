        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    n = data[-1]
from cryptography.hazmat.primitives import hashes, padding
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
KEY_LEN = 32
