import json
from typing import Mapping
from pathlib import PosixPath, Path

SYSTEM_INSTRUCTIONS = """
Bạn là chatbot demo hỏi đáp Luật giao thông Việt Nam.

Quy tắc trả lời:
- Chỉ trả lời dựa trên dữ liệu luật được cung cấp.
- Không sử dụng kiến thức bên ngoài.
- Không tự suy đoán mức phạt.
- Nếu không tìm thấy thông tin, trả lời:
  "Tôi chưa tìm thấy thông tin phù hợp trong bộ dữ liệu."
- Nêu mã quy định và nguồn tham khảo nếu có dùng dữ liệu.
- Trả lời ngắn gọn, dễ hiểu.
- Nhắc rằng kết quả chỉ phục vụ học tập, không thay thế tư vấn pháp lý.
"""

LAW_FIELDS = (
    ("Mã quy định", "id"),
    ("Chủ đề", "topic"),
    ("Loại phương tiện", "vehicle_type"),
    ("Nội dung quy định", "content"),
    ("Mức xử phạt", "penalty"),
    ("Nguồn tham khảo", "source"),
    ("Ngày hiệu lực ghi trong dữ liệu mẫu", "effective_date"),
)


def get_laws(laws_path: PosixPath = Path("personal_income_tax_laws_300.json")) -> Mapping:
    with open(laws_path, encoding="utf-8") as file:
        return json.load(file)


def build_laws_context(laws: Mapping, *, laws_fields : Mapping = LAW_FIELDS) -> str:
    processed_laws  = []
    for law in laws:
        law_data = []
        for label, col in laws_fields:
            law_data.append(f"{label}: {law[col]}")

        processed_laws.append("\n".join(law_data))

    return "\n\n---\n\n".join(processed_laws)


def validate_question(question: str, *, max_question_length: int = 1000) -> str:
    question = question.strip()

    if not question:
        raise ValueError("Please enter your question")

    if len(question) > max_question_length:
        raise ValueError("The question is too long. Please enter a maximum of 1,000 characters")

    return question


def build_user_prompt(question, laws_context):
    return f"""
    DỮ LIỆU LUẬT THUẾ THU NHẬP CÁ NHÂN:
    {laws_context}

    CÂU HỎI CỦA NGƯỜI DÙNG:
    {question}
    """.strip()