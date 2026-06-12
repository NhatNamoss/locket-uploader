import os
import sys
import uuid
from flask import Flask, request, jsonify, render_template_string

# Import Auth and LocketAPI from our local package
# We append parent path to sys.path just in case
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from locket import Auth, LocketAPI
except ImportError:
    from auth import Auth
    from api import LocketAPI

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Modern Dark Mode UI using beautiful gradients and clean typography (Inter font)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Locket Gold Media Uploader</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-gradient: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
            --card-bg: rgba(30, 41, 59, 0.7);
            --card-border: rgba(255, 255, 255, 0.08);
            --accent: #eab308;
            --accent-hover: #ca8a04;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --success: #22c55e;
            --error: #ef4444;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            font-family: 'Outfit', sans-serif;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        }

        body {
            background: var(--bg-gradient);
            color: var(--text-main);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            overflow-x: hidden;
        }

        .container {
            width: 100%;
            max-width: 520px;
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid var(--card-border);
            border-radius: 24px;
            padding: 40px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
            position: relative;
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        .header h1 {
            font-size: 28px;
            font-weight: 700;
            background: linear-gradient(to right, #ffedd5, var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
        }

        .header p {
            color: var(--text-muted);
            font-size: 14px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        .form-group label {
            display: block;
            font-size: 14px;
            font-weight: 500;
            margin-bottom: 8px;
            color: var(--text-muted);
        }

        .input-control {
            width: 100%;
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 12px 16px;
            color: var(--text-main);
            font-size: 15px;
            outline: none;
        }

        .input-control:focus {
            border-color: var(--accent);
            box-shadow: 0 0 0 2px rgba(234, 179, 8, 0.2);
        }

        .btn {
            width: 100%;
            background: var(--accent);
            color: #0f172a;
            border: none;
            border-radius: 12px;
            padding: 14px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }

        .btn:hover {
            background: var(--accent-hover);
            transform: translateY(-2px);
        }

        .btn:disabled {
            background: rgba(234, 179, 8, 0.3);
            cursor: not-allowed;
            transform: none;
        }

        .btn-secondary {
            background: transparent;
            border: 1px solid var(--card-border);
            color: var(--text-main);
            margin-top: 10px;
        }

        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.05);
        }

        /* Drag and Drop Area */
        .dropzone {
            border: 2px dashed rgba(255, 255, 255, 0.15);
            border-radius: 16px;
            padding: 30px;
            text-align: center;
            cursor: pointer;
            background: rgba(15, 23, 42, 0.3);
        }

        .dropzone:hover, .dropzone.dragover {
            border-color: var(--accent);
            background: rgba(234, 179, 8, 0.05);
        }

        .dropzone svg {
            width: 48px;
            height: 48px;
            fill: var(--text-muted);
            margin-bottom: 12px;
        }

        .dropzone p {
            font-size: 14px;
            color: var(--text-muted);
        }

        .preview-container {
            margin-top: 15px;
            display: none;
            position: relative;
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid var(--card-border);
        }

        .preview-container img, .preview-container video {
            width: 100%;
            max-height: 250px;
            object-fit: contain;
            background: #000;
            display: block;
        }

        .remove-preview {
            position: absolute;
            top: 8px;
            right: 8px;
            background: rgba(15, 23, 42, 0.8);
            border: none;
            color: var(--text-main);
            border-radius: 50%;
            width: 28px;
            height: 28px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
        }

        /* Status & Feedback styles */
        .status-box {
            padding: 12px 16px;
            border-radius: 12px;
            margin-top: 20px;
            font-size: 14px;
            display: none;
            animation: fadeIn 0.4s ease;
        }

        .status-box.success {
            background: rgba(34, 197, 94, 0.15);
            border: 1px solid rgba(34, 197, 94, 0.3);
            color: #86efac;
            display: block;
        }

        .status-box.error {
            background: rgba(239, 68, 68, 0.15);
            border: 1px solid rgba(239, 68, 68, 0.3);
            color: #fca5a5;
            display: block;
        }

        .progress-container {
            margin-top: 20px;
            display: none;
        }

        .progress-bar-bg {
            background: rgba(255, 255, 255, 0.1);
            height: 6px;
            border-radius: 3px;
            overflow: hidden;
            margin-top: 8px;
        }

        .progress-bar {
            background: var(--accent);
            height: 100%;
            width: 0%;
            border-radius: 3px;
        }

        #loginSection {
            display: block;
        }

        #uploadSection {
            display: none;
        }

        .user-badge {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--card-border);
            padding: 10px 14px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            gap: 10px;
            margin-bottom: 20px;
        }

        .user-avatar {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background: #eab308;
            object-fit: cover;
        }

        .user-info {
            display: flex;
            flex-direction: column;
        }

        .user-info .name {
            font-size: 14px;
            font-weight: 600;
        }

        .user-info .email {
            font-size: 12px;
            color: var(--text-muted);
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- HEADER -->
        <div class="header">
            <h1>Locket Uploader</h1>
            <p>Upload photos and videos directly to your friends' widgets</p>
        </div>

        <!-- LOGIN SECTION -->
        <div id="loginSection">
            <form id="loginForm">
                <div class="form-group">
                    <label for="email">Locket Email</label>
                    <input type="email" id="email" class="input-control" placeholder="example@gmail.com" required>
                </div>
                <div class="form-group">
                    <label for="password">Mật khẩu</label>
                    <input type="password" id="password" class="input-control" placeholder="••••••••" required>
                </div>
                <button type="submit" class="btn" id="loginBtn">
                    <span>Đăng nhập</span>
                </button>
            </form>
            <div id="loginStatus" class="status-box"></div>
        </div>

        <!-- UPLOAD SECTION -->
        <div id="uploadSection">
            <div class="user-badge" id="userBadge">
                <div class="user-avatar" id="avatarIcon"></div>
                <div class="user-info">
                    <span class="name" id="displayName">Loading...</span>
                    <span class="email" id="displayEmail">loading@gmail.com</span>
                </div>
            </div>

            <form id="uploadForm">
                <div class="form-group">
                    <label>Chọn Ảnh hoặc Video (.mp4)</label>
                    <div class="dropzone" id="dropzone">
                        <svg viewBox="0 0 24 24">
                            <path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM14 13v4h-4v-4H7l5-5 5 5h-3z"/>
                        </svg>
                        <p>Kéo thả hoặc click để chọn file</p>
                        <input type="file" id="fileInput" accept="image/*,video/mp4" style="display: none;">
                    </div>

                    <div class="preview-container" id="previewContainer">
                        <button type="button" class="remove-preview" id="removePreviewBtn">✕</button>
                        <img id="imgPreview" src="" alt="Preview" style="display: none;">
                        <video id="videoPreview" src="" controls style="display: none;"></video>
                    </div>
                </div>

                <div class="form-group">
                    <label for="caption">Caption (Chú thích)</label>
                    <input type="text" id="caption" class="input-control" placeholder="Nhập caption của bạn...">
                </div>

                <button type="submit" class="btn" id="uploadBtn">
                    <span>Tải lên Locket 🚀</span>
                </button>
                <button type="button" class="btn btn-secondary" id="logoutBtn">Đăng xuất</button>
            </form>

            <div class="progress-container" id="progressContainer">
                <span id="progressText">Đang chuẩn bị...</span>
                <div class="progress-bar-bg">
                    <div class="progress-bar" id="progressBar"></div>
                </div>
            </div>

            <div id="uploadStatus" class="status-box"></div>
        </div>
    </div>

    <script>
        let sessionData = null;

        const loginSection = document.getElementById('loginSection');
        const uploadSection = document.getElementById('uploadSection');
        const loginForm = document.getElementById('loginForm');
        const uploadForm = document.getElementById('uploadForm');

        const loginBtn = document.getElementById('loginBtn');
        const uploadBtn = document.getElementById('uploadBtn');
        const logoutBtn = document.getElementById('logoutBtn');

        const emailInput = document.getElementById('email');
        const passwordInput = document.getElementById('password');

        const dropzone = document.getElementById('dropzone');
        const fileInput = document.getElementById('fileInput');
        const previewContainer = document.getElementById('previewContainer');
        const imgPreview = document.getElementById('imgPreview');
        const videoPreview = document.getElementById('videoPreview');
        const removePreviewBtn = document.getElementById('removePreviewBtn');
        const captionInput = document.getElementById('caption');

        const progressContainer = document.getElementById('progressContainer');
        const progressBar = document.getElementById('progressBar');
        const progressText = document.getElementById('progressText');

        const loginStatus = document.getElementById('loginStatus');
        const uploadStatus = document.getElementById('uploadStatus');

        let selectedFile = null;

        // Login handling
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            loginStatus.style.display = 'none';
            loginBtn.disabled = true;
            loginBtn.querySelector('span').innerText = 'Đang đăng nhập...';

            try {
                const res = await fetch('/api/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        email: emailInput.value,
                        password: passwordInput.value
                    })
                });

                const data = await res.json();
                if (!res.ok) throw new Error(data.error || 'Login failed');

                sessionData = data;
                document.getElementById('displayName').innerText = data.displayName;
                document.getElementById('displayEmail').innerText = data.email;

                loginSection.style.display = 'none';
                uploadSection.style.display = 'block';
            } catch (err) {
                loginStatus.className = 'status-box error';
                loginStatus.innerText = err.message;
            } finally {
                loginBtn.disabled = false;
                loginBtn.querySelector('span').innerText = 'Đang nhập';
            }
        });

        // Logout
        logoutBtn.addEventListener('click', () => {
            sessionData = null;
            uploadSection.style.display = 'none';
            loginSection.style.display = 'block';
            loginForm.reset();
            uploadForm.reset();
            clearPreview();
        });

        // File Selection logic
        dropzone.addEventListener('click', () => fileInput.click());

        dropzone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropzone.classList.add('dragover');
        });

        dropzone.addEventListener('dragleave', () => {
            dropzone.classList.remove('dragover');
        });

        dropzone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropzone.classList.remove('dragover');
            if (e.dataTransfer.files.length) {
                handleFile(e.dataTransfer.files[0]);
            }
        });

        fileInput.addEventListener('change', (e) => {
            if (e.target.files.length) {
                handleFile(e.target.files[0]);
            }
        });

        function handleFile(file) {
            selectedFile = file;
            dropzone.style.display = 'none';
            previewContainer.style.display = 'block';

            const url = URL.createObjectURL(file);
            if (file.type.startsWith('video/')) {
                imgPreview.style.display = 'none';
                videoPreview.style.display = 'block';
                videoPreview.src = url;
            } else {
                videoPreview.style.display = 'none';
                imgPreview.style.display = 'block';
                imgPreview.src = url;
            }
        }

        removePreviewBtn.addEventListener('click', clearPreview);

        function clearPreview() {
            selectedFile = null;
            fileInput.value = '';
            dropzone.style.display = 'block';
            previewContainer.style.display = 'none';
            imgPreview.src = '';
            videoPreview.src = '';
        }

        // Upload handling
        uploadForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            if (!selectedFile) {
                alert('Vui lòng chọn 1 ảnh hoặc video!');
                return;
            }

            uploadStatus.style.display = 'none';
            progressContainer.style.display = 'block';
            uploadBtn.disabled = true;

            const updateProgress = (percentage, text) => {
                progressBar.style.width = percentage + '%';
                progressText.innerText = text;
            };

            updateProgress(10, 'Đang chuẩn bị file...');

            const formData = new FormData();
            formData.append('file', selectedFile);
            formData.append('caption', captionInput.value);
            formData.append('token', sessionData.token);
            formData.append('uid', sessionData.uid);
            formData.append('is_video', selectedFile.type.startsWith('video/') ? 'true' : 'false');

            try {
                updateProgress(30, 'Đang upload lên Firebase Storage...');
                const res = await fetch('/api/upload', {
                    method: 'POST',
                    body: formData
                });

                const data = await res.json();
                if (!res.ok) throw new Error(data.error || 'Tải lên thất bại');

                updateProgress(100, 'Đăng khoảnh khắc thành công!');
                uploadStatus.className = 'status-box success';
                uploadStatus.innerText = 'Đã đăng thành công khoảnh khắc của bạn lên Locket! 🎉';
                clearPreview();
                uploadForm.reset();
            } catch (err) {
                updateProgress(0, 'Thất bại');
                uploadStatus.className = 'status-box error';
                uploadStatus.innerText = err.message;
            } finally {
                uploadBtn.disabled = false;
                setTimeout(() => {
                    progressContainer.style.display = 'none';
                }, 3000);
            }
        });
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/api/login", methods=["POST"])
def login():
    data = request.json or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Vui lòng điền đầy đủ email và mật khẩu"}), 400

    try:
        auth = Auth(email, password)
        token = auth.get_token()
        api = LocketAPI(token)
        account_info = api.GetAccountInfo()
        
        user = account_info["users"][0]
        display_name = user.get("displayName", "Locket User")
        uid = user["localId"]

        return jsonify({
            "token": token,
            "uid": uid,
            "displayName": display_name,
            "email": email
        })
    except Exception as e:
        return jsonify({"error": f"Đăng nhập thất bại: {str(e)}"}), 401

@app.route("/api/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    caption = request.form.get("caption", "")
    token = request.form.get("token")
    uid = request.form.get("uid")
    is_video = request.form.get("is_video") == "true"

    if not file or not token or not uid:
        return jsonify({"error": "Thiếu dữ liệu upload hoặc token session đã hết hạn"}), 400

    # Save to a temporary file locally
    temp_filename = f"temp_{uuid.uuid4()}_{file.filename}"
    file.save(temp_filename)

    try:
        api = LocketAPI(token)
        
        # 1. Upload to Firebase Storage
        download_url = api.upload_to_firebase(temp_filename, uid, is_video=is_video)
        
        # 2. Post moment to Locket API
        if is_video:
            # Note: For video, Locket requires thumbnail_url and video_url.
            # In a real app we might generate a thumbnail image.
            # For simplicity, if video is uploaded, we will use a dummy placeholder thumbnail or reuse the same URL.
            # Usually, you can reuse the same mp4 URL as thumbnail or upload a dummy thumbnail.
            # Let's reuse the video download url as the thumbnail to satisfy API, or use a default one.
            post_result = api.post_moment(
                thumbnail_url=download_url,
                video_url=download_url,
                caption=caption,
                sent_to_all=True
            )
        else:
            post_result = api.post_moment(
                thumbnail_url=download_url,
                video_url=None,
                caption=caption,
                sent_to_all=True
            )

        return jsonify({"success": True, "result": post_result})
    except Exception as e:
        return jsonify({"error": f"Lỗi trong quá trình upload: {str(e)}"}), 500
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

if __name__ == "__main__":
    print("Starting Locket Uploader Server on http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)
