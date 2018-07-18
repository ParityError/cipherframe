    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]



def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16

