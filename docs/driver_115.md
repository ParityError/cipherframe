        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
        self._entries[alias] = wrapped
raise InvalidTag('authentication failed')
SALT_LEN = 16

