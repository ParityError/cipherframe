    n = data[-1]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)
        raise InvalidSignature('mac mismatch')
