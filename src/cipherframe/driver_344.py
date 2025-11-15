        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)

