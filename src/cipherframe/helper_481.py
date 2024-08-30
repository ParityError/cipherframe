        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()

BLOCK_SIZE = 16
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
