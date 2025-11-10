from flask import Flask, request, jsonify
import requests
import json
import os

# === KHỞI TẠO MÁY CHỦ FLASK ===
app = Flask(__name__)
# ==============================

# --- CẤU HÌNH CỦA BẠN ---
# ⚠️ Nhớ dán lại KEY của bạn
YOUR_API_KEY = "AIzaSyChHB8fGVGX7dJ11LtmHe8ImjjFDBIikXU" 
# -------------------------

# === HÀM GỌI API GEMINI (Bản Siêu Nhanh) ===
# Bắt buộc AI trả lời dưới 5 giây
def get_gemini_response(user_question):
    
    # 1. Dùng model "lite" (nhanh nhất)
    api_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-lite:generateContent?key={YOUR_API_KEY}"

    # 2. Ra lệnh cho AI trả lời NGẮN để kịp 5 giây
    payload = {
        "contents": [
            {
                "role": "user",
                "parts": [{"text": "Bạn là trợ lý. Hãy luôn trả lời thật ngắn gọn, dưới 40 từ."}]
            },
            {
                "role": "model",
                 "parts": [{"text": "Đã hiểu. Tôi sẽ trả lời ngắn gọn dưới 40 từ."}]
            },
            {
                "role": "user",
                "parts": [{"text": user_question}]
            }
        ]
    }
    # ==================================

    try:
        # Lần này sẽ trả lời DƯỚI 5 giây
        response = requests.post(api_url, json=payload) 
        response.raise_for_status()
        result = response.json()
        
        answer = result['candidates'][0]['content']['parts'][0]['text']
        return answer

    except Exception as e:
        print(f"Lỗi khi gọi API: {e}")
        return "Xin lỗi, tôi gặp lỗi khi xử lý."

# === CỔNG WEBHOOK (Cách 1-bước đơn giản) ===
@app.route('/webhook', methods=['POST'])
def dialogflow_webhook():
    data = request.get_json()
    intent_name = data['queryResult']['intent']['displayName']
    print(f"\n>>> (1-bước Siêu Nhanh) Đã nhận được yêucầu cho Intent: {intent_name} <<<")
    
    # Chỉ gọi khi là Default Fallback
    if intent_name == "Default Fallback Intent":
        user_question = data['queryResult']['queryText']
        print(f"Câu hỏi của người dùng: {user_question}")
        
        # Gọi AI (sẽ trả lời nhanh)
        gemini_answer = get_gemini_response(user_question)
        print(f"Câu trả lời của Gemini (ngắn): {gemini_answer}")
        
        response_to_dialogflow = {
            "fulfillmentMessages": [{"text": {"text": [gemini_answer]}}]
        }
        return jsonify(response_to_dialogflow)
    
    # Bỏ qua các intent khác (như Welcome)
    else:
        return jsonify({"fulfillmentText": "Intent khác, không gọi AI."})

# === CHẠY MÁY CHỦ (KHÔNG THAY ĐỔI) ===
if __name__ == '__main__':
    print(">>> Máy chủ Webhook (1-bước Siêu Nhanh) đang khởi động...")
    app.run(port=5000, debug=True)