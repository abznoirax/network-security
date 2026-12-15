from pymongo import MongoClient
uri = "mongodb+srv://<username>:<db_password>@<cluster_name>.yruhv7g.mongodb.net/"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)