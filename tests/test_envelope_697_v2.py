        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]

class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = block_size - (len(data) % block_size)
