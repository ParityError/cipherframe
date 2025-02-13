        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:

salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)
    return compare_digest(a, b)

from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature
