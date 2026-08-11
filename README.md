# Vietnam Corporate Credit Distress Standalone Pipeline

Dự án này cung cấp một hệ thống phân tích định lượng, mô hình hóa rủi ro tín dụng và dự báo kiệt quệ tài chính doanh nghiệp hoàn chỉnh trên thị trường chứng khoán Việt Nam. Module được thiết kế dạng **standalone** (độc lập), dễ dàng tích hợp, vận hành và nâng cấp phục vụ các mục tiêu nghiên cứu tài chính định lượng hoặc quản trị rủi ro danh mục.

---

## 💡 Ý tưởng cốt lõi (Core Concept)

Mục tiêu chính của dự án là giải quyết bài toán: **Làm thế nào để dự báo rủi ro kiệt quệ tài chính (Financial Distress) của doanh nghiệp niêm yết trước 1 năm với độ chính xác cao và không bị rò rỉ thông tin trước thời hạn (No Data Leakage)?**

Hệ thống kết hợp ba trụ cột chính trong quản trị rủi ro hiện đại:
1. **Thống kê điểm số tài chính truyền thống**: Các thang điểm chuẩn hóa học thuật (Altman, Springate, Zmijewski) làm bộ khung gán nhãn nền tảng.
2. **Mô hình cấu trúc Merton (Merton Structural Model)**: Tiếp cận rủi ro từ góc độ thị trường vốn (kết hợp cấu trúc vốn nợ và độ biến động thị trường của giá cổ phiếu).
3. **Mạng lưới lây lan hệ thống (Systemic Contagion - DebtRank)**: Mô phỏng kịch bản căng thẳng lan truyền domino giữa các doanh nghiệp khi xảy ra khủng hoảng tín dụng.
4. **Machine Learning Ensemble**: Sử dụng các mô hình máy học mạnh mẽ (XGBoost, LightGBM, CatBoost) học từ các biến động phi tuyến tính để dự báo xác suất kiệt quệ tài chính tại thời điểm $T+1$ dựa trên dữ liệu báo cáo tại thời điểm $T$.

---

## 📖 Các Mô hình & Công thức áp dụng (Formulas & References)

### 1. Chỉ số Altman Z''-Score (Dành cho thị trường mới nổi)
* **Ý nghĩa**: Đánh giá khả năng phá sản của doanh nghiệp phi sản xuất tại các thị trường mới nổi.
* **Công thức**:
  $$Z'' = 6.56X_1 + 3.26X_2 + 6.72X_3 + 1.05X_4$$
  Trong đó:
  - $X_1 = \frac{\text{Vốn lưu động (Working Capital)}}{\text{Tổng tài sản (Total Assets)}}$
  - $X_2 = \frac{\text{Lợi nhuận giữ lại (Retained Earnings)}}{\text{Tổng tài sản (Total Assets)}}$
  - $X_3 = \frac{\text{Lợi nhuận trước thuế và lãi vay (EBIT)}}{\text{Tổng tài sản (Total Assets)}}$
  - $X_4 = \frac{\text{Vốn hóa thị trường (Market Cap)}}{\text{Tổng nợ phải trả (Total Liabilities)}}$
* **Ngưỡng phân loại**:
  - $Z'' > 2.60$: Vùng An toàn (Safe Zone)
  - $1.10 \le Z'' \le 2.60$: Vùng Cảnh báo (Grey/Warning Zone)
  - $Z'' < 1.10$: Vùng Nguy hiểm (Danger/Distress Zone)

### 2. Mô hình Springate S-Score
* **Ý nghĩa**: Mô hình do Gordon Springate phát triển năm 1978 dựa trên phân tích biệt số Fisher để dự đoán phá sản.
* **Công thức**:
  $$S = 1.03A + 3.07B + 0.66C + 0.40D$$
  Trong đó:
  - $A = \frac{\text{Vốn lưu động (Working Capital)}}{\text{Tổng tài sản (Total Assets)}}$
  - $B = \frac{\text{EBIT}}{\text{Tổng tài sản (Total Assets)}}$
  - $C = \frac{\text{Lợi nhuận trước thuế (EBT)}}{\text{Nợ ngắn hạn (Current Liabilities)}}$
  - $D = \frac{\text{Doanh thu thuần (Net Revenue)}}{\text{Tổng tài sản (Total Assets)}}$
* **Ngưỡng phân loại**: Doanh nghiệp bị coi là có rủi ro kiệt quệ tài chính nếu $S < 0.862$.

### 3. Mô hình Zmijewski X-Score
* **Ý nghĩa**: Mô hình thống kê Probit được Zmijewski đề xuất năm 1984, tập trung vào khả năng thanh khoản và đòn bẩy.
* **Công thức**:
  $$X = -4.3 - 4.5 \times \text{ROA} + 5.7 \times \text{Debt Ratio} - 0.004 \times \text{Current Ratio}$$
* **Ngưỡng phân loại**: Doanh nghiệp bị coi là có rủi ro cao nếu $X > 0$.

### 4. Mô hình cấu trúc Merton (Merton Distance to Default)
* **Ý nghĩa**: Coi vốn chủ sở hữu doanh nghiệp là một quyền chọn mua (Call Option) trên tài sản của doanh nghiệp với giá thực hiện bằng giá trị sổ sách của khoản nợ.
* **Công thức**:
  - Giá trị ước lượng tài sản ($V_A$): $V_A \approx \text{Vốn hóa thị trường (E)} + \text{Tổng nợ (D)}$
  - Độ biến động tài sản ($\sigma_A$): $\sigma_A \approx \left(\frac{E}{V_A}\right) \times \sigma_E$ (Độ biến động lịch sử của giá cổ phiếu)
  - **Khoảng cách tới kiệt quệ (Distance to Default - DD)**:
    $$DD = \frac{\ln(V_A / D) + (r + \frac{\sigma_A^2}{2})T}{\sigma_A \sqrt{T}}$$
    *(với $r$ là lãi suất phi rủi ro ví dụ lợi suất TPCP 1 năm, $T = 1.0$ năm)*
  - **Xác suất kiệt quệ tài sản (Merton Probability of Default - PD)**:
    $$PD = N(-DD)$$
    *(với $N(\cdot)$ là hàm phân phối tích lũy chuẩn hóa)*

### 5. Mô hình lây lan hệ thống DebtRank
* **Ý nghĩa**: Giải thuật đo lường rủi ro hệ thống phi tuyến tính (phát triển bởi Battiston et al., 2012), xác định tầm ảnh hưởng lan truyền nợ nần domino trong mạng lưới doanh nghiệp niêm yết.
* **Công thức lan truyền**:
  Mức độ căng thẳng (stress level) $h_i(t)$ của nút $i$ tại thời điểm $t$ được cập nhật theo:
  $$h_i(t) = \min\left(1, h_i(t-1) + \sum_{j} I_{ji} \cdot [h_j(t-1) - h_j(t-2)]\right)$$
  Trong đó $I_{ji}$ đại diện cho trọng số lây lan tác động của doanh nghiệp $j$ lên $i$ (được tính dựa trên quy mô vốn hóa tương đối và mối tương quan biến động giá cổ phiếu).

---

## 🛠️ Chi tiết Luồng xử lý từng bước (Step-by-step Pipeline)

```mermaid
graph TD
    A[Step 1: Filter Tickers] --> B[Step 2: Crawl Financials via vnstock]
    B --> C[Step 2.5: Data Quality Audit & Clean]
    C --> D[Step 3: Compute 53 Financial Features]
    D --> E[Step 4: Label Distress status]
    E --> F[Step 5: Lag Dataset T+1 & Export]
    F --> G[Step 6: Train ML Models & Hyperparameter Tuning]
    G --> H[Step 7: Full-Market Executive Evaluation]
    H --> I[Step 8: Simulate Systemic DebtRank Contagion]
```

### **Step 1: Lọc doanh nghiệp (`credit_step1_filter.py`)**
* Tải danh sách doanh nghiệp niêm yết trên cả 3 sàn HOSE, HNX, UPCOM.
* Loại bỏ các định chế tài chính (Mã ngành: Ngân hàng, Bảo hiểm, Công ty Chứng khoán, Quỹ đầu tư) vì cấu trúc báo cáo của họ không có các chỉ số như Hàng tồn kho, EBIT hay Vốn lưu động chuẩn.

### **Step 2: Cào BCTC tự động (`credit_step2_crawl.py`)**
* Sử dụng API của `vnstock` v4.0.4+ để tự động kéo 3 báo cáo tài chính hàng năm: Bảng Cân đối kế toán, Báo cáo kết quả hoạt động KD, và Báo cáo lưu chuyển tiền tệ.
* Quản lý tiến trình bằng checkpoint (`crawl_checkpoint.json`) giúp tránh cào lặp lại các doanh nghiệp đã hoàn thành khi script bị gián đoạn.

### **Step 2.5: Làm sạch & Kiểm định chất lượng dữ liệu (`filter_raw_data.py`)**
* Chuẩn hóa tên cột bị lệch ngôn ngữ (Việt - Anh) của các phiên bản vnstock khác nhau.
* Chạy qua các cổng lọc chất lượng dữ liệu (DQ Gates): Loại bỏ bản ghi âm tài sản, kiểm tra cân đối kế toán (Tài sản = Nợ + Vốn chủ sở hữu với dung sai sai lệch < 5%), xử lý giá trị cực đoan.

### **Step 3: Tính toán chỉ số tài chính (`credit_step3_compute_features.py`)**
* Tính toán 53 chỉ số (Ratios) như ROAA, ROAE, EBITDA, khả năng bao phủ lãi vay (ICR), dòng tiền hoạt động/nợ ngắn hạn,...
* Chạy mô hình Merton dự phóng để tính Distance to Default ($DD$) và Probability of Default ($PD$).
* Tính toán phân vị tương đối trong ngành (Industry-Adjusted Percentiles) cho từng mã cổ phiếu để hạn chế tính sai lệch đặc thù ngành (như doanh nghiệp BĐS/Xây dựng nợ cao hay Công ty Công nghệ tài sản cố định thấp).

### **Step 4: Gán nhãn kiệt quệ tài chính (`credit_step4_label.py`)**
* Gán nhãn `distress_label` (0 hoặc 1) dựa trên các điều kiện khắc nghiệt:
  - Vốn chủ sở hữu âm ($Total\_Equity < 0$).
  - Thua lỗ ròng liên tiếp 2 năm ($PAT < 0$).
  - Dòng tiền hoạt động kinh doanh âm liên tục 3 năm ($OCF < 0$).
  - Khủng hoảng thanh khoản trầm trọng (Hệ số thanh toán hiện thời $< 0.5$).
  - Không có khả năng thanh toán lãi vay (Hệ số bao phủ lãi vay $ICR < 1$).

### **Step 5: Tạo biến trễ thời gian & Xuất file (`credit_step5_export.py`)**
* **Trụ cột chống Data Leakage**: Chuyển đổi dữ liệu về dạng Trễ thời gian ($T \rightarrow T+1$). Sử dụng các chỉ số tài chính của năm $T$ để khớp với nhãn rủi ro của năm $T+1$.
* Áp dụng kỹ thuật Winsorization tại phân vị 1% và 99% để loại bỏ các điểm dị biệt (outliers) trước khi đưa vào mô hình học máy.

### **Step 6: Huấn luyện mô hình ML (`credit_step6_train_model.py`)**
* Sử dụng kỹ thuật **SMOTE** kết hợp **Tomek Links** để tạo mẫu cân bằng dữ liệu huấn luyện.
* Chạy tối ưu hóa siêu tham số (RandomizedSearchCV) trên **11 mô hình Máy học** khác nhau để tìm ra cấu hình tối ưu.
* Xuất file mô hình tốt nhất (`best_distress_model.pkl`) và bộ chuẩn hóa (`scaler.pkl`).

### **Step 7: Dự báo sức khỏe thị trường (`credit_step7_evaluate_market.py`)**
* Áp dụng mô hình đã huấn luyện lên tập dữ liệu năm tài khóa mới nhất để tính toán phân bổ rủi ro.
* Chạy bộ lọc vĩ mô (Macro Overlay) điều chỉnh xác suất rủi ro dựa trên biến số kinh tế lớn (Lạm phát, Lãi suất liên ngân hàng).

### **Step 8: Mô phỏng khủng hoảng domino (`credit_step8_contagion_model.py`)**
* Xây dựng đồ thị mạng lưới liên kết thị trường và mô phỏng thuật toán DebtRank để xác định các doanh nghiệp "ngòi nổ" có khả năng kích hoạt khủng hoảng hệ thống nếu phá sản.

---

## 🚀 Hướng dẫn cài đặt & Vận hành nhanh

### 1. Yêu cầu hệ thống
* Python 3.10 - 3.12 (Khuyến nghị Python 3.12)

### 2. Cài đặt môi trường ảo & Thư viện
```bash
# Tạo môi trường ảo
python -m venv .venv

# Kích hoạt môi trường ảo (Windows)
.venv\Scripts\activate

# Kích hoạt môi trường ảo (Mac/Linux)
source .venv/bin/activate

# Cài đặt các thư viện yêu cầu
pip install -r requirements.txt
```

### 3. Cấu hình API Key
Tạo file `.env` ở thư mục gốc và cung cấp khóa API vnstock của bạn:
```env
VNSTOCK_API_KEY=vnstock_aad70eeb6b10489b1dcd53773d264cbc
```

### 4. Vận hành qua CLI (`run_pipeline.py`)

* **Chạy Pipeline dữ liệu (Step 1-5)**:
  ```bash
  python run_pipeline.py --pipeline
  ```
* **Huấn luyện các mô hình ML**:
  ```bash
  python run_pipeline.py --train
  ```
* **Đánh giá sức khỏe toàn thị trường**:
  ```bash
  python run_pipeline.py --evaluate
  ```
* **Mô phỏng lây lan nợ nần hệ thống**:
  ```bash
  python run_pipeline.py --contagion
  ```
