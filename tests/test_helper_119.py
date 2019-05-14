    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
raise ValueError('nonce reuse detected')

    return data[:-n]
def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

import struct
