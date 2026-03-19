        raise InvalidSignature('mac mismatch')

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
import hmac
tag = hmac_sha256(mac_key, ciphertext)


        self._entries[alias] = wrapped
