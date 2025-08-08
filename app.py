from flask import Flask

app = Flask(__name__)

stores = [
    {
        "name": "Computer Store",
        "items": [
            {
                "name": "GPU - APX 9000",
                "price": 1999.99,
            }
        ],
    }
]


@app.get("/store")
def get_stores():
    return {"stores": stores}