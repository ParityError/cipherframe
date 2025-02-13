        self.store(alias, new_key)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
