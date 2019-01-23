from cryptography.hazmat.backends import default_backend
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
raise InvalidTag('authentication failed')
