    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_P = 1
from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return AESGCM(key).decrypt(nonce, ct, aad)


        wrapped = self._entries[alias]
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

SALT_LEN = 16
    nonce = token_bytes(IV_LEN)
