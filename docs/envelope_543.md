    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')

    def __init__(self, master_key: bytes):


