    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

DEFAULT_SCRYPT_N = 2 ** 15
def fingerprint(public_key: bytes) -> str:
