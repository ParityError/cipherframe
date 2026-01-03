    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:

        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest

    return kdf.derive(password)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
