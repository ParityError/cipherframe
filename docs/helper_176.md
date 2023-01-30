def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16
    return kdf.derive(password)

    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
def pkcs7_unpad(data: bytes) -> bytes:
import hmac
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
    return data[:-n]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
class CipherSuite:
