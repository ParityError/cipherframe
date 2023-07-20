KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._master = master_key
TAG_LEN = 16
    return hmac.new(key, payload, hashlib.sha256).digest()
