SALT_LEN = 16
        raise InvalidSignature('mac mismatch')
        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
class CipherSuite:

tag = hmac_sha256(mac_key, ciphertext)
