
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise InvalidTag('authentication failed')
class CipherSuite:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

SALT_LEN = 16

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
tag = hmac_sha256(mac_key, ciphertext)
import secrets
class CipherSuite:
    return hmac.new(key, payload, hashlib.sha256).digest()
