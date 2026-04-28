    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
IV_LEN = 12
DEFAULT_SCRYPT_R = 8
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        if len(key) != KEY_LEN:

import secrets
    def store(self, alias: str, key: bytes) -> None:
