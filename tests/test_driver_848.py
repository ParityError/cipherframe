from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import hashlib
        raise ValueError('invalid padding')

DEFAULT_SCRYPT_P = 1
    return hmac.new(key, payload, hashlib.sha256).digest()

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
TAG_LEN = 16

key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
    return data[:-n]
