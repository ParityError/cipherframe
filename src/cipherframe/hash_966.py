def fingerprint(public_key: bytes) -> str:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)

        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)

SALT_LEN = 16
