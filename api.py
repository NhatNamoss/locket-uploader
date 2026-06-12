import json
import requests

class LocketAPI:
    def __init__(self, token):
        self.token = token
        # Store common headers in a dictionary for reuse
        self.headers = {
            'Accept': '*/*',
            'Accept-Language': 'en-GB,en;q=0.9',
            'Authorization': f'Bearer {self.token}',
            'Connection': 'keep-alive',
            'Content-Type': 'application/json',
            'X-Client-Version': 'iOS/FirebaseSDK/10.23.1/FirebaseCore-iOS',
            'X-Firebase-GMPID': '1:641029076083:ios:cc8eb46290d69b234fa606',
            'X-Ios-Bundle-Identifier': 'com.locket.Locket',
            'X-Firebase-AppCheck': (
                'eyJraWQiOiJNbjVDS1EiLCJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.'
                'eyJzdWIiOiIxOjY0MTAyOTA3NjA4Mzppb3M6Y2M4ZWI0NjI5MGQ2OWIyMzRmYTYwNiIsImF1ZCI6WyJwcm9qZWN0c1wvNjQxMDI5MDc2MDgzIiwicHJvamVjdHNcL2xvY2tldC00MjUyYSJdLCJwcm92aWRlciI6ImRldmljZV9jaGVja19kZXZpY2VfaWRlbnRpZmljYXRpb24iLCJpc3MiOiJodHRwczpcL1wvZmlyZWJhc2VhcHBjaGVjay5nb29nbGVhcGlzLmNvbVwvNjQxMDI5MDc2MDgzIiwiZXhwIjoxNzIyMjQwNjcwLCJpYXQiOjE3MjIyMzcwNzAsImp0aSI6ImFMTmF3aHlBc3E2a2ROT1FRTS1PT1FwX2gyTlU1ZDZGZUdIcUZoYTJZWXMifQ.'
                'C1dXXEB_4q1-hWNkEV66HmycPNRiTHLn3nBoVrwmIEQ2opJ6S9rO4h7_K2_EdsMQkut_p-dGU8GiWZyBLi6MohzIfANfWggYS_Et2l6ZjCGJish-lt6FlIForpe4PAnG6OPreEL1qyzjFqD5IBN0FvdKuhEFMpDwBHQeSuubpkfRaki67jxR016cAZy6VDb42H2dqTH2t7rhwr5VCzErtzEKm711DTrFm0Rxgnvk8TcqOhjno6CDkUvfFc4RYMDmPVIuuX6H8zNBDVcvR5LFmZD5eo38lUwwQU1BoyQfgEMXp2w86MjtYm6KrF7U9TUfrgMz9I5e66oFBn5vqIUE594Pi7jmkcxbt_mW29FH3B4HIIAzvI-4WrVgGSkVidq6kZGKDfBt5NjxBYzfDiOtWtnUyUJmziZAbXayrYkRoJP2g8DS2Dsc-NvwIXVV_29YdgxYFIW1PjhTp2gmXMVTb4uHHUaMmd0j4Y4NgtgPwcVswSwawgy3e6C6-K01X6Xx'
            )
        }

    def getUserByUsername(self, username):
        if not username:
            raise ValueError("Username is required")

        request_payload = {
            "data": {
                "username": username,
            }
        }

        response = requests.post(
            'https://api.locketcamera.com/getUserByUsername',
            headers=self.headers,
            json=request_payload
        )

        if response.ok:
            return response.json()
        else:
            raise Exception(f'API request failed with status code {response.status_code}: {response.text}')

    def changeNameAccount(self, last="", first=""):
        """Changes the first and last name of the account.

        Args:
            last (str, optional): The new last name. Defaults to "".
            first (str, optional): The new first name. Defaults to "".
        
        Returns:
            dict: The JSON response from the API if successful.
        
        Raises:
            Exception: If the API request fails.
        """
        request_payload = {
            "data": {
                "last_name": last,
                "first_name": first,
            }
        }

        response = requests.post(
            'https://api.locketcamera.com/changeProfileInfo',
            headers=self.headers,
            json=request_payload
        )

        if response.ok:
            return response.json()
        else:
            raise Exception(f'API request failed with status code {response.status_code}: {response.text}')

    def GetAccountInfo(self):
        """Gets the account info using the provided token.
        
        Returns:
            dict: The JSON response from the API if successful.
        
        Raises:
            Exception: If the API request fails.
        """
        url = "https://www.googleapis.com/identitytoolkit/v3/relyingparty/getAccountInfo?key=AIzaSyCQngaaXQIfJaH0aS2l7REgIjD7nL431So"
        headers = {
            "Accept": "*/*",
            "Accept-Encoding": "gzip, deflate, br",
            "Accept-Language": "en",
            "Content-Type": "application/json",
            "Host": "www.googleapis.com",
            "User-Agent": "FirebaseAuth.iOS/10.23.1 com.locket.Locket/1.82.0 iPhone/18.0 hw/iPhone12_1",
            "X-Client-Version": "iOS/FirebaseSDK/10.23.1/FirebaseCore-iOS",
            "X-Firebase-GMPID": "1:641029076083:ios:cc8eb46290d69b234fa606",
            "X-Ios-Bundle-Identifier": "com.locket.Locket"
        }
        request_payload = {
            "idToken": self.token
        }

        response = requests.post(url, headers=headers, json=request_payload)

        if response.ok:
            return response.json()
        else:
            raise Exception(f'API request failed with status code {response.status_code}: {response.text}')

    def getLastMoment(self):
        """Gets the latest moment using the provided token.
        
        Returns:
            dict: The JSON response from the API if successful.
        
        Raises:
            Exception: If the API request fails.
        """
        request_payload = {
            "data": {
                "excluded_users": [],
                "fetch_streak": False,
                "should_count_missed_moments": True
            }
        }

        response = requests.post(
            'https://api.locketcamera.com/getLatestMomentV2',
            headers=self.headers,
            json=request_payload
        )

        if response.ok:
            return response.json()
        else:
            raise Exception(f'API request failed with status code {response.status_code}: {response.text}')

    def upload_to_firebase(self, local_file_path, firebase_uid, is_video=False):
        """Uploads a file to Locket's Firebase Storage bucket 'locket-img'

        Args:
            local_file_path (str): Path to the local file to upload.
            firebase_uid (str): Firebase localId of the user.
            is_video (bool): True if uploading a video, False if image.

        Returns:
            str: Public GCS download URL for the uploaded file.
        """
        import os
        import random
        import string
        import urllib.parse

        if not os.path.exists(local_file_path):
            raise FileNotFoundError(f"File not found: {local_file_path}")

        # Create a random 20-character filename
        chars = string.ascii_letters + string.digits
        rand_name = ''.join(random.choices(chars, k=20))
        ext = ".mp4" if is_video else ".webp"
        nameimg = f"{rand_name}{ext}"

        # Choose the path inside Firebase Storage
        if is_video:
            destination_path = f"users/{firebase_uid}/moments/{nameimg}"
            content_type = "video/mp4"
        else:
            destination_path = f"users/{firebase_uid}/moments/thumbnails/{nameimg}"
            content_type = "image/webp"

        bucket_name = "locket-img"

        # 1. Start resumable session
        init_url = f"https://firebasestorage.googleapis.com/v0/b/{bucket_name}/o?uploadType=resumable&name={urllib.parse.quote(destination_path, safe='')}"

        init_headers = {
            'content-type': 'application/json; charset=UTF-8',
            'authorization': f'Bearer {self.token}',
            'x-goog-upload-protocol': 'resumable',
            'accept': '*/*',
            'x-goog-upload-command': 'start',
            'x-goog-upload-content-length': str(os.path.getsize(local_file_path)),
            'accept-language': 'vi-VN,vi;q=0.9',
            'x-firebase-storage-version': 'ios/10.13.0',
            'user-agent': 'com.locket.Locket/1.43.1 iPhone/17.3 hw/iPhone15_3 (GTMSUF/1)',
            'x-goog-upload-content-type': content_type,
            'x-firebase-gmpid': '1:641029076083:ios:cc8eb46290d69b234fa606'
        }

        init_data = {
            "name": destination_path,
            "contentType": content_type,
            "metadata": {
                "creator": firebase_uid,
                "visibility": "private"
            }
        }

        init_res = requests.post(init_url, headers=init_headers, json=init_data)
        if not init_res.ok:
            raise Exception(f"Firebase Storage upload initialization failed: {init_res.status_code} {init_res.text}")

        # Extract upload URL
        upload_url = init_res.headers.get("X-Goog-Upload-URL")
        if not upload_url:
            raise Exception("Failed to get X-Goog-Upload-URL from Firebase Storage initialization headers")

        # 2. Upload file bytes
        upload_headers = {
            'content-type': 'application/octet-stream',
            'x-goog-upload-protocol': 'resumable',
            'x-goog-upload-command': 'upload, finalize',
            'x-goog-upload-offset': '0'
        }

        with open(local_file_path, "rb") as f:
            upload_res = requests.put(upload_url, headers=upload_headers, data=f)

        if not upload_res.ok:
            raise Exception(f"Firebase Storage file body upload failed: {upload_res.status_code} {upload_res.text}")

        # 3. Retrieve token and build public URL
        result_json = upload_res.json()
        download_token = result_json.get("downloadTokens")
        if not download_token:
            raise Exception("Upload succeeded but no downloadTokens returned in metadata")

        encoded_path = urllib.parse.quote(destination_path, safe='')
        download_url = f"https://firebasestorage.googleapis.com/v0/b/{bucket_name}/o/{encoded_path}?alt=media&token={download_token}"
        return download_url

    def post_moment(self, thumbnail_url, video_url=None, caption="", recipients=None, sent_to_all=None):
        """Posts a moment to Locket feed

        Args:
            thumbnail_url (str): Public URL of the photo (or video thumbnail).
            video_url (str, optional): Public URL of the video (.mp4). None if photo.
            caption (str, optional): Caption text.
            recipients (list, optional): List of friend UIDs.
            sent_to_all (bool, optional): Whether to share with all friends.

        Returns:
            dict: API response JSON if successful.
        """
        data = {
            "caption": caption,
            "thumbnail_url": thumbnail_url
        }

        if video_url:
            data["video_url"] = video_url

        if recipients is not None:
            data["recipients"] = recipients
        else:
            data["recipients"] = []

        if sent_to_all is not None:
            data["sent_to_all"] = sent_to_all
        else:
            data["sent_to_all"] = True

        request_payload = {
            "data": data
        }

        response = requests.post(
            'https://api.locketcamera.com/postMoment',
            headers=self.headers,
            json=request_payload
        )

        if response.ok:
            return response.json()
        else:
            raise Exception(f'postMoment failed with status code {response.status_code}: {response.text}')
