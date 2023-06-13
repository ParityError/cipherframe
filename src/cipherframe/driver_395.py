        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._key, blob, aad)
raise InvalidTag('authentication failed')
import hashlib
MAX_NONCE_REUSE = 0
        raise InvalidSignature('mac mismatch')
    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

