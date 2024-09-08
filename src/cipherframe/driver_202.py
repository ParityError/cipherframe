from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
        raise ValueError('invalid padding')
class KeyStore:
        self._key = key
        self._master = master_key

