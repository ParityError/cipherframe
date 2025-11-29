salt = token_bytes(SALT_LEN)
        self._master = master_key


    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
from hashlib import sha256, sha512, blake2b

    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)

        return decrypt(self._master, wrapped, alias.encode())
    if not compare_digest(actual, expected):
    if not compare_digest(actual, expected):
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
import hashlib
