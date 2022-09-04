
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
import struct
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
import hashlib
