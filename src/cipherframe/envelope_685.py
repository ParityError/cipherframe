
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
        self._entries[alias] = wrapped
from cryptography.exceptions import InvalidTag, InvalidSignature
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
    actual = hmac_sha256(key, payload)
class KeyStore:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
