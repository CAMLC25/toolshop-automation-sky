# toolshop-automation-sky

![CI](https://github.com/CAMLC25/toolshop-automation-sky/actions/workflows/ci.yml/badge.svg)

Dự án kiểm thử tự động (End-to-End UI, API, Route Mocking & BDD) cho hệ thống **Practice Software Testing (Toolshop)** sử dụng **Python**, **Pytest**, **Playwright** và **pytest-bdd** theo mô hình Page Object Model (POM).

---

## Phân công công việc (Sprint 1 – Sprint 3)

| Sprint | Thành viên | Nhiệm vụ chính |
|---|---|---|
| **Sprint 1** | **Cảm** (`CAMLC25`) | Khởi tạo repo, cấu hình `conftest.py`, `BasePage`, `HomePage`, `ProductPage`, `CartPage`, `LoginPage`, `ContactPage`, `AccountPage` và 4 Smoke Test UI (`test_smoke.py`). |
| **Sprint 1** | **Cường** | Thiết lập môi trường, cấu trúc dữ liệu mẫu, rà soát POM và phối hợp kiểm thử Smoke. |
| **Sprint 2** | **Cảm** (`CAMLC25`) | Hoàn thiện 10 Test API (`tests/api/`), 2 Test Route Mocking (`test_network.py`), fixture `logged_in_page` (`storage_state`). |
| **Sprint 2** | **Cường** | Bổ sung `filter_by_category` trong `HomePage` và 8 Test UI mới (`test_ui_features.py`) hoàn thành 12 Test UI phủ 6 nhóm chức năng. |
| **Sprint 2B** | **Cảm** (`CAMLC25`) | Triển khai 2 kịch bản BDD cho Shopping Cart (`tests/bdd/cart.feature`, `test_cart_bdd.py`) và cấu hình `pytest.ini`. |
| **Sprint 2B** | **Cường** | Tích hợp Docker Toolshop (`toolshop/`) và thiết lập GitHub Actions CI chạy song song 3 trình duyệt `[chromium, firefox, webkit]` (`.github/workflows/ci.yml`). |
| **Sprint 3** | **Cảm** (`CAMLC25`) | Bổ sung job `buggy` trong `.github/workflows/ci.yml`, siết chặt assertion phát hiện lỗi trên môi trường BUGGY và lập báo cáo lỗi `docs/BUG_REPORT.md`. |
| **Sprint 3** | **Cường** | Thực hiện quy trình AI có kiểm chứng (`tests/ui/test_contact_ai.py` với 2 commit riêng biệt), hoàn thiện `README.md`, kiểm tra luật đồ án và mở PR tổng hợp. |

---

## Hướng dẫn cài đặt & chạy trên máy cá nhân

### 1. Cài đặt môi trường
```powershell
git clone https://github.com/CAMLC25/toolshop-automation-sky.git
cd toolshop-automation-sky

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
playwright install chromium
```

Tạo file `.env` từ `.env.example` (không commit `.env` lên Git):
```powershell
Copy-Item .env.example .env
```

### 2. Chạy kiểm thử trên môi trường **PROD**
Mặc định trong `.env`:
```env
BASE_URL=https://practicesoftwaretesting.com
API_URL=https://api.practicesoftwaretesting.com
ROUTE_PREFIX=
```
Lệnh chạy:
```powershell
# Chạy toàn bộ test suite
pytest -v

# Chạy theo nhóm marker
pytest -m smoke -v
pytest -m ui -v
pytest -m api -v
pytest -m bdd -v
```

### 3. Chạy kiểm thử trên môi trường **BUGGY**
Sử dụng biến môi trường trỏ tới bản Toolshop BUGGY (hash routing `/#`):
```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"

pytest --tracing retain-on-failure --screenshot only-on-failure -v
```
> Xem chi tiết các lỗi đã phát hiện trên môi trường BUGGY tại: **[docs/BUG_REPORT.md](docs/BUG_REPORT.md)**.

---

## Kết quả CI & Trace Viewer (Sprint 2)

### Kết quả CI

![CI xanh](docs/screenshots/ci-green.png)

### Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

---

## Bảng Test Case (27 Test Cases)

| ID | Chức năng | Mô tả | Các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| **API-01** | Cart API | Tạo giỏ hàng và thêm sản phẩm | `POST /carts` tạo giỏ, `POST /carts/{id}` thêm sản phẩm, `GET /carts/{id}` kiểm tra | `quantity = 2` | HTTP 200/201, giỏ lưu đúng ID sản phẩm và `quantity = 2` |
| **API-02** | Products API | Kiểm tra phân trang & cấu trúc sản phẩm | `GET /products?page=1` | `page = 1` | HTTP 200, có `data`, `current_page = 1`, mỗi item có `id`, `name`, `price` |
| **API-03..06** | Search API | Tìm kiếm sản phẩm theo từ khóa (`parametrize`) | `GET /products/search?q=<kw>` | `pliers`, `hammer`, `saw`, `wrench` | HTTP 200, mọi tên sản phẩm trả về đều chứa từ khóa |
| **API-07..08** | Auth & Error API | Kiểm tra endpoint bảo vệ và tài nguyên không tồn tại | `GET /users/me` (không token), `GET /products/does-not-exist` | `/users/me`, `/products/does-not-exist` | Trả về mã `401` và `404` tương ứng |
| **API-09** | Users API | Đăng ký với body rỗng | `POST /users/register` với `{}` | `{}` | HTTP `422` kèm thông báo lỗi validate các trường bắt buộc |
| **API-10** | Users API | Lấy thông tin user bằng token hợp lệ | Đăng nhập lấy JWT token, gọi `GET /users/me` | Tài khoản QA hợp lệ | HTTP 200, `email` trả về khớp với tài khoản đăng nhập |
| **NET-01** | Route Mocking | Chặn tải ảnh nhưng trang chủ vẫn hiển thị sản phẩm | `page.route` abort request ảnh (`*.avif`, `*.jpg`, `*.png`), mở `/` | Request ảnh bị abort | Danh sách tên sản phẩm vẫn hiển thị đầy đủ |
| **NET-02** | Route Mocking | Giả lập API trả về danh sách sản phẩm rỗng | `page.route` fulfill `/products` với `{"data": []}`, mở `/` | `{"data": []}` | Hiển thị thông báo `"There are no products found."` |
| **UI-01** | Tìm kiếm (Smoke) | Tìm kiếm theo từ khóa hợp lệ | Mở `/`, kiểm tra header/nút Search, tìm `"pliers"` | `"pliers"` | Header `"Contact"`, nút `"Search"`, mọi sản phẩm hiển thị chứa `"pliers"` |
| **UI-02** | Tìm kiếm | Tìm kiếm từ khóa không tồn tại | Mở `/`, tìm `"zzz-no-such-tool"` | `"zzz-no-such-tool"` | Hiển thị `"There are no products found."` và 0 thẻ sản phẩm |
| **UI-03** | Bộ lọc (Sort) | Sắp xếp sản phẩm theo giá tăng dần | Mở `/`, chọn sort `price,asc`, chờ `sorting_completed` | `price,asc` | Danh sách giá trang đầu tiên tăng dần (`prices == sorted(prices)`) |
| **UI-04** | Bộ lọc (Category) | Lọc sản phẩm theo checkbox danh mục | Mở `/`, tick checkbox `"Hammer"`, chờ API `/products` | `"Hammer"` | Tất cả sản phẩm hiển thị đều thuộc nhóm Hammer |
| **UI-05** | Chi tiết sản phẩm | Xem chi tiết tên và giá sản phẩm | Mở `/`, click `"Claw Hammer"` | `"Claw Hammer"` | Tên hiển thị `"Claw Hammer"`, đơn giá `> 0` |
| **UI-06** | Chi tiết SP (Smoke) | Thêm sản phẩm với số lượng 3 vào giỏ | Mở `"Claw Hammer"`, chọn số lượng `3`, bấm Add to cart | `quantity = 3` | Toast `"Product added to shopping cart"`, badge giỏ hàng hiển thị `3` |
| **UI-07** | Giỏ hàng | Kiểm tra công thức `đơn giá × số lượng` và tổng tiền | Mở `"Combination Pliers"`, thêm `quantity = 2`, vào giỏ | `quantity = 2` | Line total = `unit_price * 2`, tổng giỏ = tổng các dòng |
| **UI-08** | Giỏ hàng | Nút Continue Shopping quay về trang chủ | Thêm `"Hammer"` vào giỏ, vào trang giỏ, bấm Continue Shopping | `"Hammer"` | Quay về trang chủ và lưới sản phẩm hiển thị lại |
| **UI-09** | Xác thực (Smoke) | Đăng nhập sai mật khẩu | Mở `/auth/login`, nhập email không tồn tại và sai mật khẩu | `nobody-here@example.com` | Hiển thị `"Invalid email or password"`, URL giữ nguyên `/auth/login` |
| **UI-10** | Xác thực | Submit form đăng nhập rỗng | Mở `/auth/login`, bấm Login không nhập gì | Email `""`, Password `""` | Hiển thị `"Email is required"` và `"Password is required"` |
| **UI-11** | Liên hệ (Smoke) | Submit form liên hệ rỗng | Mở `/contact`, bấm Send | Form rỗng | Hiển thị `"Subject is required"` và `"Message is required"` |
| **UI-12** | Tài khoản | Tái sử dụng trạng thái đăng nhập (`storage_state`) | Dùng fixture `logged_in_page`, mở `/account` | `logged_in_page` | Tiêu đề `"My account"`, menu hiển thị tên `"QA Bot"` |
| **UI-13** | Liên hệ (AI) | Kiểm tra thiếu Subject và đính kèm file khác 0 byte | Mở `/contact`, điền form bỏ trống Subject, đính kèm file `.txt` có nội dung | File `.txt` > 0 byte | Hiển thị `"Subject is required"` và `"File should be empty."` |
| **BDD-01..02** | Giỏ hàng (BDD) | Thêm sản phẩm tính đúng thành tiền & tổng tiền | Given mở trang chủ, When thêm SP với số lượng N và mở giỏ, Then kiểm tra tổng | `("Combination Pliers", 1)`, `("Claw Hammer", 3)` | Line total = `unit_price * N` và `cart_total == sum(line_totals)` |

---

## Sử dụng AI (AI có kiểm chứng)

Quy trình sinh code bằng AI luôn đi kèm bước **soát lỗi và chuẩn hóa POM** thành 2 commit tách biệt:

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `tests/ui/test_contact_ai.py::test_contact_missing_subject_and_non_empty_file_shows_errors` | Antigravity AI | Sinh test kiểm tra validate form Contact và upload file đính kèm `README.md` | 1. Dùng `time.sleep(1)` gây chậm/flaky.<br>2. Hardcode URL `https://practicesoftwaretesting.com/contact`.<br>3. Đặt locator thô (`get_by_test_id`, `page.locator`) trực tiếp trong `tests/`.<br>4. Đính kèm `README.md` (file repo) thay vì tạo file tạm.<br>5. Assertion yếu chỉ check `to_be_visible()` mà không kiểm nội dung `"Subject is required"` / `"File should be empty."`, thiếu docstring 3 dòng và marker `@pytest.mark.ui`. | 1. Xóa `time.sleep(1)`, dùng auto-wait của Playwright `expect(...)`.<br>2. Dùng `ContactPage(page).open()` theo chuẩn POM và cập nhật `ContactPage.fill_form()` hỗ trợ `subject=""`.<br>3. Dùng `tmp_path` tạo file `note.txt` có nội dung để kiểm chứng quy tắc file 0 byte.<br>4. Assert chính xác `"Subject is required"` và `"File should be empty."`.<br>5. Thêm `@pytest.mark.ui` và docstring 3 dòng (`Goal`, `Precondition`, `Expected`). | Draft: `45eab61`<br>Fix: `5407590` |

---

## Báo cáo lỗi (Bug Report)

Xem chi tiết 5 lỗi (BUG-001 đến BUG-005) kèm ảnh chụp màn hình và trace trên môi trường **Toolshop BUGGY** tại:
- 📄 **[docs/BUG_REPORT.md](docs/BUG_REPORT.md)**
