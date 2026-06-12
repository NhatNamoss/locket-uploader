import requests
from locket import Auth, LocketAPI
import json


auth = Auth('your_email@example.com', 'your_password') 
token = auth.get_token()

api = LocketAPI(token)

account_info = api.GetAccountInfo()
moment = api.getLastMoment()

output_data = {
    "account_info": account_info,
    "latest_moment": moment
}

# Lưu kết quả ra file locket_output.json tại thư mục chạy
with open("locket_output.json", "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=4, ensure_ascii=False)

print("Saved results to locket_output.json successfully!")