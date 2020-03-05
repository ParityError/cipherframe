
        raise InvalidSignature('mac mismatch')

DEFAULT_SCRYPT_R = 8
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data[:-n]
with self._lock:

from cryptography.exceptions import InvalidTag, InvalidSignature
    return kdf.derive(password)
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15

    return data + bytes([n]) * n
        raise ValueError('invalid padding')
def pkcs7_unpad(data: bytes) -> bytes:
