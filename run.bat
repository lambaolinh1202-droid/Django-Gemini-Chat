@echo off
echo Đang khoi dong server va mo trinh duyet...

:: Tự động bật trình duyệt web trỏ thẳng vào Django trước (hoặc sau khi chạy server)
start http://127.0.0.1:8000/

:: Kích hoạt môi trường ảo và chạy server
call venv\Scripts\activate
python manage.py runserver

pause