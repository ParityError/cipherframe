
        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
