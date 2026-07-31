from django.shortcuts import render
from google import genai
from dotenv import load_dotenv
import os

# Đọc biến môi trường từ file .env
load_dotenv()

# Khởi tạo Gemini Client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def chat_view(request):
    response_text = ""
    user_message = ""

    if request.method == "POST":
        user_message = request.POST.get("message", "").strip()

        if user_message:
            try:
                response = client.models.generate_content(
                    model="models/gemini-3.1-flash-lite",
                    contents=user_message,
                )
                response_text = response.text
            except Exception as e:
                response_text = f"Lỗi: {e}"

    return render(
        request,
        "chat_app/chat.html",
        {
            "response_text": response_text,
            "user_message": user_message,
        },
    )


