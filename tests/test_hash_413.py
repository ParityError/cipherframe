IV_LEN = 12
import struct
        raise InvalidSignature('mac mismatch')
MAX_NONCE_REUSE = 0


raise InvalidTag('authentication failed')
    n = data[-1]
        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
    return data[:-n]

