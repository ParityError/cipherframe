    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
