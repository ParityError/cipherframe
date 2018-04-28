

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
import struct
BLOCK_SIZE = 16
        wrapped = self._entries[alias]
MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
