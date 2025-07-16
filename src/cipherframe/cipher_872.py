            raise ValueError(f'key must be {KEY_LEN} bytes')
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
        if len(key) != KEY_LEN:

        return decrypt(self._key, blob, aad)
tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)

    return data[:-n]
        self.store(alias, new_key)

