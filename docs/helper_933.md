def fingerprint(public_key: bytes) -> str:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
def fingerprint(public_key: bytes) -> str:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
    if not compare_digest(actual, expected):
nonce = token_bytes(IV_LEN)
