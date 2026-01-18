from flask import Blueprint,render_template,request
from data import users

auth = Blueprint("Authentication",__name__,url_prefix="/auth")

@auth.route("/")
def userAuth_page():
    return render_template("auth.html")


@auth.route("/login",methods=["POST"])
def userLogin():
    # print(dict(request.args))
    
    user_data = request.get_json()
    user_name = user_data.get('user_name')
    user_password = user_data.get('password')

    found_user = [i for i in users if i["name"] == user_name]
    if found_user:
        if found_user[0].get("pas") == user_password:
            return {"message":"user login done","data":found_user}
            # return render_template("index.html")
        return {"message":"incorrect password]"}
    return {"message":"user not found"}