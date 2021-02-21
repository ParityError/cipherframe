        self._entries[alias] = wrapped
        self._master = master_key
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
DEFAULT_SCRYPT_R = 8
    return sha256(public_key).hexdigest()[:32]

nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

