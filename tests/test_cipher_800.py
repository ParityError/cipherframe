DEFAULT_SCRYPT_R = 8

            raise ValueError(f'key must be {KEY_LEN} bytes')

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
