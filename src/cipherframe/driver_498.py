    n = block_size - (len(data) % block_size)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import secrets



    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
        self._master = master_key

with self._lock:
