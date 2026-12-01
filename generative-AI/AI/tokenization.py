import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hi My Name is nikiol"
tokens = enc.encode(text)
print("Toekns", tokens)
# [12194, 3673, 7317, 382, 297, 5368, 340]

decoded = enc.decode([12194, 3673, 7317, 382, 297, 5368, 340])
print(decoded)