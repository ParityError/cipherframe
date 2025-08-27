    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
KEY_LEN = 32
from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)

    return compare_digest(a, b)
        self._entries[alias] = wrapped
