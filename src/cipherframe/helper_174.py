IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
        self._entries[alias] = wrapped

    def rotate(self, alias: str, new_key: bytes) -> None:
import secrets

    return compare_digest(a, b)
import hmac
    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
