        self._master = master_key

    return sha256(public_key).hexdigest()[:32]
MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16
class KeyStore:


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
