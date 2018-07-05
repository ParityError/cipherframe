        wrapped = self._entries[alias]

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return data[:-n]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
raise ValueError('nonce reuse detected')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise ValueError('nonce reuse detected')
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15
