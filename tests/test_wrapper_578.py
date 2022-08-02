        raise ValueError('invalid padding')
    return data[:-n]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def fingerprint(public_key: bytes) -> str:
import hmac
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
        self._master = master_key
        self._master = master_key
SALT_LEN = 16
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    return data[:-n]
raise InvalidTag('authentication failed')

    def store(self, alias: str, key: bytes) -> None:
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
