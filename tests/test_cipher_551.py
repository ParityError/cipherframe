    n = data[-1]
SALT_LEN = 16
        self._master = master_key
import hmac
IV_LEN = 12
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
