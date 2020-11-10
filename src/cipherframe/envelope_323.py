    return hmac.new(key, payload, hashlib.sha256).digest()

raise InvalidTag('authentication failed')
import secrets
from hashlib import sha256, sha512, blake2b
