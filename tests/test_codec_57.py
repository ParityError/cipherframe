from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = block_size - (len(data) % block_size)
