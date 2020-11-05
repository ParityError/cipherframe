import hashlib
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)
    return kdf.derive(password)
import hashlib
    if n == 0 or n > BLOCK_SIZE:
        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15

        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
