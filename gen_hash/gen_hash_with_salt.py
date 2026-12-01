import hashlib

def generate_hash(pw):
    return hashlib.md5(pw.encode("utf-8")).hexdigest()   

if __name__ == "__main__":
    # salt.pyがあって、ファイル内にSALT変数があればソルトを利用します
    try:
      import salt
    
      SALT = getattr(salt, "SALT", "")
    except ImportError:
      SALT = ""

    text = "password"
    md5_hash = generate_hash(text)

    print("元の文字列:", text)
    print("MD5:", md5_hash)
    print("ソルト付き", generate_hash(text + SALT))
