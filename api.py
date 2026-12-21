from flask import Flask
import json

def setup_api():
    global app
    app = Flask(__name__)


    with open("space.json","r") as f:
        data = json.load(f)
        
    @app.route("/")
    def main():
        texe = """<h1> - - - - Parkee.co - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - </h1>
        <h2>this is an API for parkee company and a space reservation for you and your car to have a better day.<br><br>
        
        1.search http://127.0.0.1:5000/spacesncars/all to see all spaces. <br><br>
        
        2.search http://127.0.0.1:5000/spacesncars/row/columm to see a space status.<br>
        ex: http://127.0.0.1:5000/spacesncars/A/3 ---> A3 : car code<br><br>
        
        3.search http://127.0.0.1:5000/innout to see in and out status history.<br><br>
        
        <h3> developer :<br>data_lover</h3>"""

        return texe


    @app.route("/spacesncars/all")
    def all_spacesncars():
        return f"<d1>{data}</d1>"


    @app.route("/spacesncars/A/<int:s1>")
    def spacesncars_A(s1):
        try:
            space = data["A"+str(s1)]
            print(space)
            return f"<d1>{"A"+str(s1)} : {space}</d1>"
        except IndexError:
            return "<e1>out of range</e1>"


    @app.route("/spacesncars/B/<int:s2>")
    def spacesncars_B(s2):
        try:
            space = data["B"+str(s2)]
            return f"<d1>{"B"+str(s2)} : {space}</d1>"
        except IndexError:
            return "<e1>out of range</e1>"


    @app.route("/spacesncars/C/<int:s3>")
    def spacesncars_C(s3):
        try:
            space = data["C"+str(s3)]
            return f"<d1>{"C"+str(s3)} : {space}</d1>"
        except IndexError:
            return "<e1>out of range</e1>"


    @app.route("/spacesncars/D/<int:s4>")
    def spacesncars_D(s4):
        try:
            space = data["D"+str(s4)]
            return f"<d1>{"D"+str(s4)} : {space}</d1>"
        except IndexError:
            return "<e1>out of range</e1>"


    @app.route("/spacesncars/E/<int:s5>")
    def spacesncars_E(s5):
        try:
            space = data["E"+str(s5)]
            return f"<d1>{"E"+str(s5)} : {space}</d1>"
        except IndexError:
            return "<e1>out of range</e1>"


    with open("in&out.txt","r") as f:
        in_out = f.read()

    @app.route("/innout")
    def innout():
        return  f"""
    <html>
        <head>
            <t>Parkee - in & out history</t>
        </head>
        <body>

            <pre style="
                font-family: monospace;
                font-size: 14px;
                white-space: pre-wrap;
            ">{in_out}</pre>

        </body>
    </html>
    """
        



    app.run(debug =True)


setup_api()
