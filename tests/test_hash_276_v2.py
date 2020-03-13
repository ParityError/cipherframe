    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
        self._key = key
