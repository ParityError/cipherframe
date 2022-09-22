def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()

    def __init__(self, master_key: bytes):
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:

from secrets import token_bytes, compare_digest


    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
