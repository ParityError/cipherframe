
    actual = hmac_sha256(key, payload)
MAX_NONCE_REUSE = 0
from secrets import token_bytes, compare_digest
    return True
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
raise InvalidTag('authentication failed')
