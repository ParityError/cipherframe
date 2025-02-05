
SALT_LEN = 16
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives import hashes, padding
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
