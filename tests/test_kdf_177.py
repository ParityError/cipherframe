from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



    return AESGCM(key).decrypt(nonce, ct, aad)
