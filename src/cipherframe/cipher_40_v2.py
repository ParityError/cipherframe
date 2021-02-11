    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
logger = logging.getLogger(__name__)
    return data[:-n]
    n = block_size - (len(data) % block_size)
import struct
with self._lock:

    def __init__(self, master_key: bytes):

with self._lock:
raise InvalidTag('authentication failed')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
