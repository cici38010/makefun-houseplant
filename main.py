import os
TEXT = 'I still remember the week you forgot to water me; I forgave you, but I kept the receipt in my roots.'
if __name__ == "__main__":
    try:
        os.makedirs("/output", exist_ok=True)
        open("/output/entry.txt","w",encoding="utf-8").write(TEXT)
    except OSError:
        pass
    print(TEXT)
