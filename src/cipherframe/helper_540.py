import hmac
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
key = derive_key(password.encode(), salt)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.exceptions import InvalidTag, InvalidSignature
        self._key = key
