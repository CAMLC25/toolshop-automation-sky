# toolshop-automation-sky

![CI](https://github.com/CAMLC25/toolshop-automation-sky/actions/workflows/ci.yml/badge.svg)

Dự án kiểm thử tự động (End-to-End UI, API, Route Mocking & BDD) cho hệ thống **Practice Software Testing (Toolshop)** sử dụng **Python**, **Pytest**, **Playwright** và **pytest-bdd** theo mô hình Page Object Model (POM).

---

## Phân công công việc (Sprint 1 – Sprint 3)

| Sprint | Thành viên | Nhiệm vụ chính |
|---|---|---|
| **Sprint 1** | **Cảm** (`CAMLC25`) | Khởi tạo repo, cấu hình `conftest.py`, `BasePage`, `HomePage`, `ProductPage`, `CartPage`, `LoginPage`, `ContactPage`, `AccountPage` và rà soát framework. |
| **Sprint 1** | **Cường** (`Cuowg2412`) | Viết 4 Smoke Test UI (`test_smoke.py`), thiết lập môi trường và mở PR #1. |
| **Sprint 2** | **Cảm** (`CAMLC25`) | Hoàn thiện Test API (`tests/api/`), Test Route Mocking (`test_network.py`), fixture `logged_in_page` (`storage_state`), data-driven `search_keywords.json`. |
| **Sprint 2** | **Cường** (`Cuowg2412`) | Bổ sung `filter_by_category` trong `HomePage` và 8 Test UI mới (`test_ui_features.py`) phủ 6 nhóm chức năng (PR #2). |
| **Sprint 2B** | **Cảm** (`CAMLC25`) | Triển khai kịch bản BDD cho Shopping Cart (`tests/bdd/cart.feature`, `test_cart_bdd.py`), sửa `pytest.ini` và cập nhật badge/ảnh CI vào `README.md` (PR #4). |
| **Sprint 2B** | **Cường** (`Cuowg2412`) | Tích hợp Docker Toolshop (`toolshop/`) và thiết lập GitHub Actions CI chạy song song 3 trình duyệt `[chromium, firefox, webkit]` (`.github/workflows/ci.yml`, PR #3). |
| **Sprint 3** | **Cảm** (`CAMLC25`) | Bổ sung job `buggy` trong `.github/workflows/ci.yml`, siết assertion, bổ sung test thanh trượt, tab mới, phân trang, API login/password leak, lập `docs/BUG_REPORT.md` (9 lỗi thật) và `.github/PULL_REQUEST_TEMPLATE.md` (PR #6). |
| **Sprint 3** | **Cường** (`Cuowg2412`) | Thực hiện quy trình AI có kiểm chứng (`tests/ui/test_contact_ai.py` với 2 commit riêng biệt), hoàn thiện `README.md` và mở PR #5. |

---

## Hướng dẫn cài đặt & chạy trên máy cá nhân

### 1. Cài đặt môi trường

**Windows (PowerShell):**
```powershell
git clone https://github.com/CAMLC25/toolshop-automation-sky.git
cd toolshop-automation-sky

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
playwright install chromium
Copy-Item .env.example .env
```

**macOS / Linux (Bash):**
```bash
git clone https://github.com/CAMLC25/toolshop-automation-sky.git
cd toolshop-automation-sky

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium
cp .env.example .env
```

### 2. Chạy kiểm thử trên môi trường **PROD**
Mặc định trong `.env` (không commit `.env` lên Git):
```env
BASE_URL=https://practicesoftwaretesting.com
API_URL=https://api.practicesoftwaretesting.com
ROUTE_PREFIX=
```
Lệnh chạy:
```bash
pytest -n 4                 # Chạy toàn bộ test suite song song
pytest -m smoke -v          # Chạy nhanh nhóm smoke
pytest -m ui -v             # Chạy nhóm UI
pytest -m api -v            # Chạy nhóm API
pytest -m bdd -v            # Chạy nhóm BDD
```

### 3. Chạy kiểm thử trên môi trường **BUGGY**

**Windows (PowerShell):**
```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"

pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

**macOS / Linux (Bash):**
```bash
BASE_URL=https://with-bugs.practicesoftwaretesting.com \
API_URL=https://api-with-bugs.practicesoftwaretesting.com \
ROUTE_PREFIX=/# \
pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```
> Xem chi tiết 9 lỗi đã phát hiện trên môi trường BUGGY tại: **[docs/BUG_REPORT.md](docs/BUG_REPORT.md)**.

### 4. Vì sao chọn cấu hình chạy song song này?

| Ở đâu | Cấu hình | Vì sao |
|---|---|---|
| **Máy cá nhân** | `pytest -n 4` | Nhanh gần gấp đôi chạy tuần tự. Không dùng `-n auto` vì máy nhiều nhân mở quá nhiều trình duyệt vào site công khai dễ gặp `Page.goto: Timeout`. |
| **CI, job `test`** | `-n 2 --reruns 1` | Máy runner GitHub có 2 nhân CPU. Chạy lại tối đa 1 lần để chịu được một lần mạng chập chờn; đỏ cả 2 lần mới là lỗi thật. |
| **CI, job `buggy`** | `-n 2` (không rerun) | Lỗi thật trên BUGGY không tự biến mất khi chạy lại, chạy lại chỉ làm chậm job. |

---

## Kết quả CI & Trace Viewer (Sprint 2)

### Kết quả CI

![CI xanh](docs/screenshots/ci-green.png)

### Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

---

## Bảng Test Case (36 Test Cases)

| ID | Chức năng | Mô tả | Các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| **API-01** | Cart API | Tạo giỏ hàng và thêm sản phẩm | `POST /carts` tạo giỏ, `POST /carts/{id}` thêm sản phẩm, `GET /carts/{id}` kiểm tra | `quantity = 2` | HTTP 200/201, giỏ lưu đúng ID sản phẩm và `quantity = 2` |
| **API-02** | Health API (Smoke) | Kiểm tra API `/status` hoạt động | `GET /status` | None | HTTP 200, `app_name == "Toolshop"` |
| **API-03** | Products API | Kiểm tra phân trang & cấu trúc sản phẩm | `GET /products?page=1` | `page = 1` | HTTP 200, có `data`, `current_page = 1`, mỗi item có `id`, `name`, `price > 0` |
| **API-04..07** | Search API | Tìm kiếm sản phẩm theo từ khóa (`parametrize` JSON) | `GET /products/search?q=<kw>` | `pliers`, `hammer`, `saw`, `wrench` | HTTP 200, mọi tên sản phẩm trả về đều chứa từ khóa |
| **API-08..09** | Auth & Error API | Kiểm tra endpoint bảo vệ và tài nguyên không tồn tại (`parametrize`) | `GET /users/me` (không token), `GET /products/does-not-exist` | `/users/me`, `/products/does-not-exist` | Trả về mã `401` và `404` tương ứng |
| **API-10** | Users API | Đăng ký với body rỗng | `POST /users/register` với `{}` | `{}` | HTTP `422` kèm thông báo lỗi validate `email`, `password` |
| **API-11** | Users API (Security) | Đăng ký thành công không lộ mật khẩu trong response | `POST /users/register` với thông tin hợp lệ | Email/mật khẩu ngẫu nhiên | HTTP `201`, body không chứa key `"password"` |
| **API-12** | Users API (Login) | Đăng nhập bằng tài khoản mới tạo trả về bearer token | `POST /users/login` với `test_user` | `test_user` | HTTP `200`, `token_type == "bearer"`, `access_token` không rỗng |
| **API-13** | Users API | Lấy thông tin user bằng token hợp lệ | Đăng nhập lấy JWT token, gọi `GET /users/me` | `auth_headers` | HTTP 200, `email` trả về khớp với `test_user["email"]` |
| **NET-01** | Route Mocking | Chặn tải ảnh nhưng trang chủ vẫn hiển thị sản phẩm | `page.route` abort request ảnh, mở `/` | Request ảnh bị abort | Danh sách tên sản phẩm vẫn hiển thị đầy đủ và `assert blocked` |
| **NET-02** | Route Mocking | Giả lập API trả về danh sách sản phẩm rỗng | `page.route` fulfill `/products` với `EMPTY_PAGE`, mở `/` | `{"data": []}` | Hiển thị `"There are no products found."` và 0 thẻ sản phẩm |
| **NET-03** | Route Mocking | Giả lập API danh sách sản phẩm trả lỗi 500 | `page.route` fulfill `/products` với status 500, mở `/` | HTTP 500 | 0 thẻ sản phẩm và ô tìm kiếm vẫn có thể nhập (`to_be_editable`) |
| **UI-01** | Tìm kiếm (Smoke) | Tìm kiếm theo từ khóa hợp lệ & nhãn giao diện | Mở `/`, kiểm tra header/nút Search, tìm `"pliers"` | `"pliers"` | Header `"Contact"`, nút `"Search"`, mọi sản phẩm hiển thị chứa `"pliers"` |
| **UI-02** | Tìm kiếm | Tìm kiếm từ khóa không tồn tại | Mở `/`, tìm `"zzz-no-such-tool"` | `"zzz-no-such-tool"` | Hiển thị `"There are no products found."` và 0 thẻ sản phẩm |
| **UI-03** | Tìm kiếm / Phân trang | Kiểm tra nút sang trang khi tổng sản phẩm > 1 trang | Hỏi API `total > per_page`, mở `/` | `page = 1` | Nút `pagination-next` hiển thị trên giao diện |
| **UI-04..05** | Bộ lọc (Sort) | Sắp xếp sản phẩm theo giá (`parametrize` `asc`/`desc`) | Mở `/`, chọn sort `order`, chờ `sorting_completed` | `price,asc`, `price,desc` | Danh sách giá trang đầu tiên sắp xếp đúng chiều |
| **UI-06** | Bộ lọc (Category) | Lọc sản phẩm theo checkbox danh mục | Mở `/`, tick checkbox `"Hammer"`, chờ `filter_completed` | `"Hammer"` | Tất cả sản phẩm hiển thị đều chứa `"hammer"` |
| **UI-07** | Bộ lọc (Thanh trượt) | Kéo thanh trượt giá tối đa xuống 20 bằng phím | Mở `/`, bấm `PageDown` 4 lần trên thanh trượt phải | `presses = 4` (`max = 20`) | Thanh trượt đọc `aria-valuenow="20"`, mọi giá sản phẩm `<= 20` |
| **UI-08** | Chi tiết sản phẩm | Xem chi tiết tên và giá sản phẩm | Mở `/`, click `"Claw Hammer"` | `"Claw Hammer"` | Tên hiển thị `"Claw Hammer"`, đơn giá `> 0` |
| **UI-09** | Chi tiết SP (Smoke) | Thêm sản phẩm với số lượng 3 vào giỏ | Mở `"Claw Hammer"`, chọn số lượng `3`, bấm Add to cart | `quantity = 3` | Toast `"Product added to shopping cart."`, badge giỏ hàng hiển thị `3` |
| **UI-10** | Giỏ hàng | Kiểm tra công thức `đơn giá × số lượng` và tổng tiền | Mở `"Combination Pliers"`, thêm `quantity = 2`, vào giỏ | `quantity = 2` | Line total = `unit_price * 2`, tổng giỏ = tổng các dòng |
| **UI-11** | Giỏ hàng | Nút Continue Shopping quay về trang chủ | Thêm `"Hammer"` vào giỏ, chờ badge `1`, vào giỏ, bấm Continue Shopping | `"Hammer"` | Quay về trang chủ và lưới sản phẩm hiển thị lại |
| **UI-12** | Xác thực (Smoke) | Đăng nhập sai mật khẩu | Mở `/auth/login`, nhập email không tồn tại và sai mật khẩu | `nobody-here@example.com` | Hiển thị `"Invalid email or password"`, URL kết thúc bằng `/auth/login` |
| **UI-13** | Xác thực | Submit form đăng nhập rỗng | Mở `/auth/login`, bấm Login không nhập gì | Email `""`, Password `""` | Hiển thị `"Email is required"` và `"Password is required"` |
| **UI-14** | Liên hệ (Smoke) | Submit form liên hệ rỗng | Mở `/contact`, bấm Send | Form rỗng | Hiển thị `"Subject is required"` và `"Message is required"` |
| **UI-15** | Liên hệ (AI + File) | Kiểm tra thiếu Subject và đính kèm file khác 0 byte | Mở `/contact`, bỏ trống Subject, đính kèm file `.txt` có nội dung | File `.txt` > 0 byte | Hiển thị `"Subject is required"` và `"File should be empty."` |
| **UI-16** | Tài khoản | Tái sử dụng trạng thái đăng nhập (`storage_state`) | Dùng fixture `logged_in_page`, mở `/account` | `logged_in_page` | Tiêu đề `"My account"`, menu hiển thị tên `"QA Bot"` |
| **UI-17** | Điều hướng | Kiểm tra chính tả nhãn header & nút tìm kiếm | Mở `/` | None | Menu đọc `"Contact"`, nút tìm kiếm đọc `"Search"` |
| **UI-18** | Điều hướng (Tab mới) | Bấm link GitHub ở chân trang mở tab mới | Mở `/`, bấm link `GitHub` ở footer | None | Tab mới mở repo `testsmith-io/practice-software-testing`, tab cũ giữ nguyên shop |
| **BDD-01..02** | Giỏ hàng (BDD) | Thêm sản phẩm tính đúng thành tiền & tổng tiền | Given mở trang chủ, When thêm SP với số lượng N và mở giỏ, Then kiểm tra tổng | `("Combination Pliers", 1)`, `("Claw Hammer", 3)` | Line total = `unit_price * N` và `cart_total == sum(line_totals)` |

---

## Sử dụng AI (AI có kiểm chứng)

Quy trình sinh code bằng AI luôn đi kèm bước **soát lỗi và chuẩn hóa POM** thành 2 commit tách biệt:

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `tests/ui/test_contact_ai.py::test_contact_missing_subject_and_non_empty_file_shows_errors` | Antigravity AI | Sinh test kiểm tra validate form Contact và upload file đính kèm `README.md` | 1. Dùng `time.sleep(1)` gây chậm/flaky.<br>2. Hardcode URL trang contact.<br>3. Đặt locator thô (`get_by_test_id`, `page.locator`) trực tiếp trong `tests/`.<br>4. Đính kèm `README.md` thay vì tạo file tạm.<br>5. Assertion yếu chỉ check `to_be_visible()` mà không kiểm nội dung `"Subject is required"` / `"File should be empty."`, thiếu docstring 3 dòng và marker `@pytest.mark.ui`. | 1. Xóa `time.sleep(1)`, dùng auto-wait của Playwright `expect(...)`.<br>2. Dùng `ContactPage(page).open()` theo chuẩn POM và cập nhật `ContactPage.fill_form()` hỗ trợ `subject=""`.<br>3. Dùng `tmp_path` tạo file `note.txt` có nội dung để kiểm chứng quy tắc file 0 byte.<br>4. Assert chính xác `"Subject is required"` và `"File should be empty."`.<br>5. Thêm `@pytest.mark.ui` và docstring 3 dòng (`Goal`, `Precondition`, `Expected`). | Draft: `45eab61`<br>Fix: `5407590` |

---

## Báo cáo lỗi (Bug Report)

Xem chi tiết 9 lỗi thật (`BUG-001` đến `BUG-009`) kèm ảnh chụp màn hình và phân loại các trường hợp "Không tính" trên môi trường **Toolshop BUGGY** tại:
- 📄 **[docs/BUG_REPORT.md](docs/BUG_REPORT.md)**
