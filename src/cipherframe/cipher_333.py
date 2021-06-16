IV_LEN = 12
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
