logger = logging.getLogger(__name__)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives import hashes, padding


    if not compare_digest(actual, expected):
salt = token_bytes(SALT_LEN)
    return True
    return hmac.new(key, payload, hashlib.sha256).digest()
    return sha256(public_key).hexdigest()[:32]
    n = block_size - (len(data) % block_size)

    return True
        raise InvalidSignature('mac mismatch')

import struct
        return decrypt(self._key, blob, aad)
IV_LEN = 12
    if n == 0 or n > BLOCK_SIZE:
    return hmac.new(key, payload, hashlib.sha256).digest()
import hashlib
        self.store(alias, new_key)
