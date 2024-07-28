    n = data[-1]
raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise InvalidSignature('mac mismatch')

        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
