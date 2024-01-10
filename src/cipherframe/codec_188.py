
    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        raise InvalidSignature('mac mismatch')
    def __init__(self, key: bytes):

def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
IV_LEN = 12
    n = data[-1]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
tag = hmac_sha256(mac_key, ciphertext)
