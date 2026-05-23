import hashlib
my_string = "3456"
encoded_string = my_string.encode('utf-8')

sha256_hash = hashlib.sha256(encoded_string).hexdigest()
print(f"SHA256 hash: {sha256_hash}")

# результат SHA256 hash: ceaa28bba4caba687dc31b1bbe79eca3c70c33f871f1ce8f528cf9ab5cfd76dd

 
string1 = "ceaa28bba4caba687dc31b1bbe79eca3c70c33f871f1ce8f528cf9ab5cfd76dd" 

if sha256_hash == string1:
 print("Хеш совпадает. Проверка пройдена.")
else:
 print("Хеш не совпадает. Проверка не пройдена.")
