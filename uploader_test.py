import sys
import os

# Import Auth and LocketAPI from our local package
from locket import Auth, LocketAPI

def main():
    import sys
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    # 1. Login
    print("Logging in to Locket...")
    auth = Auth('your_email@example.com', 'your_password')
    token = auth.get_token()
    api = LocketAPI(token)

    # 2. Get user info
    print("Fetching account info...")
    account_info = api.GetAccountInfo()
    uid = account_info['users'][0]['localId']
    display_name = account_info['users'][0].get('displayName', 'Unknown')
    print(f"Logged in as: {display_name} (UID: {uid})")

    # 3. Path to sample image
    sample_img = "sample.png"
    if not os.path.exists(sample_img):
        print(f"Error: {sample_img} does not exist. Please make sure it's in the root folder.")
        sys.exit(1)

    # 4. Upload to Firebase Storage
    print("Uploading image to Firebase Storage...")
    download_url = api.upload_to_firebase(sample_img, uid, is_video=False)
    print(f"Upload successful! Download URL:\n{download_url}")

    # 5. Post Moment to Locket
    print("Posting moment to Locket...")
    post_result = api.post_moment(
        thumbnail_url=download_url,
        video_url=None,
        caption="Sunset Test from Python Uploader! 🌄",
        sent_to_all=True
    )
    print("Post Moment response:")
    import json
    print(json.dumps(post_result, indent=4, ensure_ascii=False))

if __name__ == "__main__":
    main()
