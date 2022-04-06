    return sha256(public_key).hexdigest()[:32]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:

def fingerprint(public_key: bytes) -> str:
