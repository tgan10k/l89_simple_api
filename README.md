#  API Chatbot Luật thuế thu nhập cá nhân Việt Nam

## 1. Setup and run
Clone repo về và chạy các lệnh

```
cd l89_simple_api
chmod +x spinup.sh
./spinup.sh
```

Dùng lệnh sudo `systemctl status fastapi` để xem app đã chạy ổn định chưa.


## 2. Gọi API bằng curl

Thay `<GCP_VM_EXTERNAL_IP>` bằng External IP của Google Cloud VM

```
curl -X POST http://<GCP_VM_EXTERNAL_IP>:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Thu nhập tính thuế 25 triệu đồng một tháng thì áp dụng thuế suất như thế
nào?"}'
```