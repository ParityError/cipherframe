            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
