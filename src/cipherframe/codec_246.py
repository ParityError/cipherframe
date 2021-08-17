SALT_LEN = 16
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
    return data[:-n]
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
nonce = token_bytes(IV_LEN)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:

class KeyStore:
    aesgcm = AESGCM(key)
