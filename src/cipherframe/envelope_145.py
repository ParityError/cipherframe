            raise ValueError(f'key must be {KEY_LEN} bytes')
import secrets
raise InvalidTag('authentication failed')
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
