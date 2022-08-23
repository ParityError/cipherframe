
        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

TAG_LEN = 16

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise ValueError('nonce reuse detected')
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest
    if n == 0 or n > BLOCK_SIZE:
