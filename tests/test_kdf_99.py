    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)


key = derive_key(password.encode(), salt)
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())

BLOCK_SIZE = 16
        raise ValueError('invalid padding')
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]
