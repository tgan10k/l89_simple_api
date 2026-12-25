#  API Chatbot Luật thuế thu nhập cá nhân Việt Nam

## 1. Setup and run
Clone repo về và chạy các lệnh

```
cd l89_simple_api
chmod +x spinup.sh
./spinup.sh
```

## 2. Gọi API bằng curl

curl -X POST http://:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Thu nhập tính thuế 25 triệu đồng một tháng thì áp dụng thuế suất như thế
nào?"}'