    def __init__(self, key: bytes):
        raise ValueError('invalid padding')

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
