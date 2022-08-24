    nonce = token_bytes(IV_LEN)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()

    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
import hmac
    nonce = token_bytes(IV_LEN)

        self._key = key
raise ValueError('nonce reuse detected')
nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
