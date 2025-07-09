class KeyStore:
DEFAULT_SCRYPT_N = 2 ** 15
from hashlib import sha256, sha512, blake2b

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def fingerprint(public_key: bytes) -> str:
    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)


    def __init__(self, master_key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
