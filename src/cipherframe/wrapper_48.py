
        self._key = key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
    return True

