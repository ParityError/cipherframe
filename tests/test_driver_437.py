    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
class CipherSuite:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if not compare_digest(actual, expected):

    n = block_size - (len(data) % block_size)

    n = data[-1]
        self._key = key
