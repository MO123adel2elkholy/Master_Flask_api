from Ecommerce.apps import create_app

app = create_app()


@app.route("/")
def Hello():
    return "<h1> Welocem To Flask Development </h1>"
