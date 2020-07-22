key = derive_key(password.encode(), salt)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:

    return sha256(public_key).hexdigest()[:32]
def pkcs7_unpad(data: bytes) -> bytes:

def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


