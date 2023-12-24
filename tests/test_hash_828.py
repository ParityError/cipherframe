from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_R = 8
import struct
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')
import hmac
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding


from hashlib import sha256, sha512, blake2b
import secrets
        return encrypt(self._key, plaintext, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):

        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:
