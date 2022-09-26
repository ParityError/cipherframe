
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    def __init__(self, key: bytes):

    return data + bytes([n]) * n
    return data + bytes([n]) * n
class CipherSuite:
