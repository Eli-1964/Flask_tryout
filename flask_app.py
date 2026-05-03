from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "<Have a nice day>Hello world!<Have a nice day>"
if __name__ == '__main__':
  app.run(port=5000, debug=True)