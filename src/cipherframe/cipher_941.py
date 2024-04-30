
        if len(key) != KEY_LEN:
MAX_NONCE_REUSE = 0
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)
import hmac
        wrapped = self._entries[alias]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
