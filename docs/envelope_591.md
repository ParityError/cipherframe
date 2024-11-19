    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
import secrets
