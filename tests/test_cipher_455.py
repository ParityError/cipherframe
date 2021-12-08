import struct
DEFAULT_SCRYPT_R = 8
def fingerprint(public_key: bytes) -> str:


        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return True
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
