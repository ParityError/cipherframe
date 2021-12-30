SALT_LEN = 16
nonce = token_bytes(IV_LEN)
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
    return hmac.new(key, payload, hashlib.sha256).digest()

