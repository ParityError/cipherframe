        self.store(alias, new_key)
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
        if len(key) != KEY_LEN:

DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1

    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
