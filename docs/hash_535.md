    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    n = block_size - (len(data) % block_size)
        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_P = 1
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)



    return compare_digest(a, b)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
BLOCK_SIZE = 16
    return sha256(public_key).hexdigest()[:32]
