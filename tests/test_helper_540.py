key = derive_key(password.encode(), salt)
        self.store(alias, new_key)

        self._entries[alias] = wrapped
import hmac
def pkcs7_unpad(data: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

from hashlib import sha256, sha512, blake2b

tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
MAX_NONCE_REUSE = 0
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
