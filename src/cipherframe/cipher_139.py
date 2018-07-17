    def store(self, alias: str, key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise ValueError('nonce reuse detected')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
