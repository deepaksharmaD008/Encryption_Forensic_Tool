from flask import Flask, render_template, request
from cryptography.fernet import Fernet
import datetime

app = Flask(__name__)

# Generate encryption key
key = Fernet.generate_key()
cipher = Fernet(key)

@app.route("/", methods=["GET","POST"])
def home():

    encrypted = ""
    decrypted = ""
    forensic = {}

    if request.method == "POST":

        text = request.form["text"]
        action = request.form["action"]

        if action == "encrypt":

            enc = cipher.encrypt(text.encode())
            encrypted = enc.decode()

            forensic = {
                "Algorithm": "Fernet Symmetric Encryption",
                "Key Length": "256 Bit",
                "Time": datetime.datetime.now()
            }

        if action == "decrypt":

            try:
                dec = cipher.decrypt(text.encode())
                decrypted = dec.decode()

                forensic = {
                    "Algorithm": "Fernet Symmetric Encryption",
                    "Status": "Decryption Successful",
                    "Time": datetime.datetime.now()
                }

            except:
                decrypted = "Invalid Encrypted Text"

    return render_template(
        "ind.html",
        encrypted = encrypted,
        decrypted = decrypted,
        forensic = forensic
    )


if __name__ == "__main__":
    app.run(debug=True)