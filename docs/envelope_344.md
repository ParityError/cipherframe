from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
import hmac
        self._master = master_key
        self._master = master_key
