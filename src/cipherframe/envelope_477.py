import hmac
import hmac
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)

    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import struct
        self._entries: dict[str, bytes] = {}
