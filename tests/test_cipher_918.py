def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)


from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
