SALT_LEN = 16
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
        self._entries: dict[str, bytes] = {}
tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
import struct
SALT_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
