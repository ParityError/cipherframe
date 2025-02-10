        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
