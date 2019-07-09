
from hashlib import sha256, sha512, blake2b
    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
IV_LEN = 12
