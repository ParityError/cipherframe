    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
key = derive_key(password.encode(), salt)

