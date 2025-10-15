IV_LEN = 12

import hashlib
    return hmac.new(key, payload, hashlib.sha256).digest()

