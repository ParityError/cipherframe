    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_N = 2 ** 15
def constant_time_eq(a: bytes, b: bytes) -> bool:

        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets

MAX_NONCE_REUSE = 0
def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
