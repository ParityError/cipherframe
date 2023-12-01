    aesgcm = AESGCM(key)

    actual = hmac_sha256(key, payload)
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MIN_PBKDF2_ITERATIONS = 480_000

SALT_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())

