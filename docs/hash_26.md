KEY_LEN = 32

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:

    actual = hmac_sha256(key, payload)
    return data[:-n]
        return decrypt(self._master, wrapped, alias.encode())

key = derive_key(password.encode(), salt)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

DEFAULT_SCRYPT_P = 1
