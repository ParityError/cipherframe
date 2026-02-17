        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
KEY_LEN = 32
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
