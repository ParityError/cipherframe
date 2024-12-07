        self._key = key
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)

