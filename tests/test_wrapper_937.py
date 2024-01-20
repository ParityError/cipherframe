        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
DEFAULT_SCRYPT_N = 2 ** 15
SALT_LEN = 16


        wrapped = self._entries[alias]
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
    return hmac.new(key, payload, hashlib.sha256).digest()
tag = hmac_sha256(mac_key, ciphertext)
    return True
from secrets import token_bytes, compare_digest
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
    return compare_digest(a, b)
