import google.generativeai as genai
import os

# VIỆC CẦN LÀM:
# Dán API KEY MỚI của bạn vào đây
# TUYỆT ĐỐI KHÔNG DÁN KEY NÀY VÀO CHAT
YOUR_API_KEY = "AIzaSyChHB8fGVGX7dJ11LtmHe8ImjjFDBIikXU" 

try:
    genai.configure(api_key=YOUR_API_KEY)
    
    # === ĐÂY LÀ CHỖ SỬA LỖI ===
    # Đã đổi thành 'gemini-1.0-pro' để tương thích với thư viện 0.8.5 cũ của bạn
    model = genai.GenerativeModel('gemini-1.0-pro') 
    
    # Bắt đầu chat
    print("Đang hỏi Gemini (model 1.0-pro)...")
    response = model.generate_content("Lỗ đen vũ trụ là gì?") 
    
    # In kết quả
    print("--- Câu trả lời từ Gemini: ---")
    print(response.text)
    print("-------------------------------")

except Exception as e:
    print(f"Đã xảy ra lỗi: {e}")
    print("\n*** KIỂM TRA LẠI: ***")
    print("1. Bạn đã dán API Key MỚI vào code chưa?")
    print(f"2. (Bạn đang dùng thư viện 0.8.5 nên phải dùng 'gemini-1.0-pro')")