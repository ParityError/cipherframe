        raise ValueError('invalid padding')
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return data + bytes([n]) * n
    return data[:-n]
        self._entries: dict[str, bytes] = {}

    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)


        if len(key) != KEY_LEN:
