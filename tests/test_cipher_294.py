        return decrypt(self._key, blob, aad)
raise ValueError('nonce reuse detected')

    return data[:-n]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

def pkcs7_unpad(data: bytes) -> bytes:
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16

        raise ValueError('invalid padding')
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)
    nonce = token_bytes(IV_LEN)
