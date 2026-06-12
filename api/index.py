import sys
import os
# Thêm thư mục gốc của repo vào sys.path để Python có thể import uploader_app, auth, api
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from uploader_app import app
