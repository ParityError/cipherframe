        raise InvalidSignature('mac mismatch')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
import hashlib

