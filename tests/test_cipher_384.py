        self.store(alias, new_key)
    return data[:-n]
        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_R = 8

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')

salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
