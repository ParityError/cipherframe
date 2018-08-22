    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]



tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:

def pkcs7_unpad(data: bytes) -> bytes:
