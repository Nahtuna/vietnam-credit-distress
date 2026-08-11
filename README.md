# Finvista Corporate Credit Distress Standalone Pipeline

Dự án này là module độc lập tách ra từ hệ thống Finvista, chuyên trách việc thu thập dữ liệu báo cáo tài chính từ sàn chứng khoán Việt Nam qua `vnstock`, xử lý và gán nhãn trạng thái kiệt quệ tài chính, huấn luyện các mô hình Machine Learning (XGBoost, Random Forest, Calibrated LR...) và mô phỏng lây lan rủi ro hệ thống (DebtRank).

## Cấu trúc thư mục
* `data/`: Dữ liệu thô và tập dữ liệu đã chế biến.
* `artifacts/`: Model checkpoint, scaler, và các cấu hình lưu trữ.
* `src/`: Mã nguồn tổ chức module.
* `run_pipeline.py`: Entrypoint chính để vận hành pipeline.

## Hướng dẫn cài đặt
1. Tạo môi trường ảo:
```bash
python -m venv .venv
.venv\Scripts\activate
```
2. Cài đặt các thư viện yêu cầu:
```bash
pip install -r requirements.txt
```
3. Tạo file `.env` ở thư mục gốc và khai báo VNSTOCK API Key:
```env
VNSTOCK_API_KEY=your_key_here
```

## Cách chạy
* Chạy toàn bộ pipeline xử lý dữ liệu (Step 1-5):
```bash
python run_pipeline.py --pipeline
```
* Huấn luyện lại mô hình XGBoost và các mô hình học máy:
```bash
python run_pipeline.py --train
```
* Dự báo rủi ro kiệt quệ tài chính trên toàn thị trường:
```bash
python run_pipeline.py --evaluate
```
* Mô phỏng DebtRank lây lan hệ thống:
```bash
python run_pipeline.py --contagion
```
