# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html` (16 failed, 19 passed, 1 error on 2026-12-02)

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Authentication | Empty login form shows `"Invalid email or password"` instead of field required errors | Medium | `tests/ui/test_ui_features.py::test_login_empty_form_shows_required_errors` |
| BUG-002 | Header & Search UI | Header menu "Contact" and Search button misspelled as `"Contakt"` and `"Serch"` | Low | `tests/ui/test_smoke.py::test_search_keyword_shows_matching_products` |
| BUG-003 | Shopping Cart | Cart line total displays `$0.00` instead of `unit_price * quantity` | High | `tests/ui/test_ui_features.py::test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-004 | Product Detail | Adding product to cart displays error toast `"Oeps, something went wrong."` | High | `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge` |
| BUG-005 | Search API | `GET /products/search?q=wrench` returns unrelated products | High | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` |
| BUG-006 | Users API | `POST /users/register` exposes `password` field in `201` JSON response | Critical | `tests/api/test_users_api.py::test_register_response_does_not_expose_password` |
| BUG-007 | Price Filter (Slider) | Setting max price slider to `20` fails to filter out products over `$20` | High | `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20` |
| BUG-008 | Search Empty State | Searching unknown keyword omits `"There are no products found."` message | Medium | `tests/ui/test_ui_features.py::test_search_unknown_keyword_shows_no_results_message` |
| BUG-009 | Contact Attachment | Uploading non-empty `.txt` file does not show `"File should be empty."` error | Medium | `tests/ui/test_contact_ai.py::test_contact_missing_subject_and_non_empty_file_shows_errors` |

---

## BUG-001 - Empty login form shows `"Invalid email or password"` instead of field required errors

- **Feature:** Authentication (Login)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Leave both the Email and Password fields empty.
  3. Click the **Login** button (`data-test="login-submit"`).
- **Expected:** Validation error messages `"Email is required"` (`data-test="email-error"`) and `"Password is required"` (`data-test="password-error"`) appear below the respective input fields.
- **Actual:** No field validation errors (`email-error` / `password-error`) are displayed; instead, the form shows `"Invalid email or password"`.
- **Detected by:** `tests/ui/test_ui_features.py::test_login_empty_form_shows_required_errors`
- **Evidence:** `docs/screenshots/BUG-001.png`, trace in artifact `report-buggy`
- **Notes:** None.

---

## BUG-002 - Header menu "Contact" and Search button misspelled as `"Contakt"` and `"Serch"`

- **Feature:** Navigation Header & Search Control
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open the home page `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Observe the **Contact** link in the top navigation bar.
  3. Observe the **Search** submit button next to the search input box on the left sidebar.
- **Expected:** Navigation link displays `"Contact"` and search button displays `"Search"`.
- **Actual:** Navigation link displays `"Contakt"` and search button displays `"Serch"`.
- **Detected by:** `tests/ui/test_smoke.py::test_search_keyword_shows_matching_products` (and `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`)
- **Evidence:** `docs/screenshots/BUG-002.png`, trace in artifact `report-buggy`
- **Notes:** Typo on `"Contakt"` appears across all pages sharing the header navigation bar. Counted once.

---

## BUG-003 - Cart line total displays `$0.00` instead of `unit_price * quantity`

- **Feature:** Shopping Cart Calculation
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/` and select **Combination Pliers** (`$14.15`).
  2. Set quantity to `2` and click **Add to cart**.
  3. Open the shopping cart (`/#/checkout`) and inspect the line price for **Combination Pliers**.
- **Expected:** The line price equals `$28.30` (`$14.15 * 2`).
- **Actual:** The line price displays `$0.00` (`[0.0]`).
- **Detected by:** `tests/ui/test_ui_features.py::test_cart_line_price_equals_unit_price_times_quantity` (also fails `tests/bdd/test_cart_bdd.py`)
- **Evidence:** `docs/screenshots/BUG-003.png`, trace in artifact `report-buggy`
- **Notes:** Multiple tests fail due to this single defect; counted as 1 bug.

---

## BUG-004 - Adding product to cart displays error toast `"Oeps, something went wrong."`

- **Feature:** Product Detail (Add to Cart)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/` and click on **Claw Hammer**.
  2. Set quantity to `3` and click **Add to cart**.
  3. Observe the toast notification message.
- **Expected:** Toast notification displays `"Product added to shopping cart."`.
- **Actual:** Danger toast notification displays `"Oeps, something went wrong."`.
- **Detected by:** `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge`
- **Evidence:** `docs/screenshots/BUG-004.png`, trace in artifact `report-buggy`
- **Notes:** None.

---

## BUG-005 - `GET /products/search?q=wrench` returns unrelated products

- **Feature:** Product Search API
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send `GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench`.
  2. Inspect the `name` field of every item in the returned `data` array.
- **Expected:** Every returned product name matches the search keyword `"wrench"`.
- **Actual:** API returns `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']` — 3 out of 4 items do not contain `"wrench"`.
- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Evidence:** `docs/screenshots/BUG-005.png`, failure details in `report-buggy.html` (artifact `report-buggy`)
- **Notes:** None.

---

## BUG-006 - `POST /users/register` exposes `password` field in `201` JSON response

- **Feature:** Users Registration API (Security)
- **Environment:** https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Send `POST https://api-with-bugs.practicesoftwaretesting.com/users/register` with a valid new user payload (flat address fields).
  2. Inspect the `201 Created` JSON response body.
- **Expected:** Response omits the `password` key for security (as observed on PROD).
- **Actual:** Response body includes the `"password"` field (`'3960b920e94dde382ebad747194ac08aa563195d79d0045413669eef2225c860'`).
- **Detected by:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`
- **Evidence:** `docs/screenshots/BUG-006.png`, failure details in `report-buggy.html` (artifact `report-buggy`)
- **Notes:** Sensitive credential data should never be returned in API responses.

---

## BUG-007 - Setting max price slider to `20` fails to filter out products over `$20`

- **Feature:** Home Page Price Range Slider
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Focus the right handle of the Price Range slider (`ngx-slider-max`) and press `PageDown` 4 times until max price is `20` (`1 - 20`).
  3. Inspect the prices of the products displayed in the grid.
- **Expected:** Only products priced at `$20.00` or below are displayed.
- **Actual:** The grid still displays products above `$20.00` (e.g., **Bolt Cutters** at `$48.41` in `[14.15, 12.01, 48.41, 14.24, 9.17, 13.41, ...]`).
- **Detected by:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`
- **Evidence:** `docs/screenshots/BUG-007.png`, trace in artifact `report-buggy`
- **Notes:** None.

---

## BUG-008 - Searching unknown keyword omits `"There are no products found."` message

- **Feature:** Product Search (Empty State)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Type `zzz-no-such-tool` into the search input box and click the Search button.
  3. Inspect the empty product grid area.
- **Expected:** The message `"There are no products found."` (`data-test="no-results"`) is displayed.
- **Actual:** Heading shows `"0 products found for 'zzz-no-such-tool'"`, but the `no-results` message `"There are no products found."` is missing (`element(s) not found`).
- **Detected by:** `tests/ui/test_ui_features.py::test_search_unknown_keyword_shows_no_results_message`
- **Evidence:** `docs/screenshots/BUG-008.png`, trace in artifact `report-buggy`
- **Notes:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` also fails for the same reason. Counted once.

---

## BUG-009 - Uploading non-empty `.txt` file does not show `"File should be empty."` error

- **Feature:** Contact Form (File Attachment Validation)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/contact`.
  2. Fill in First name, Last name, Email, and Message (50+ chars), leaving Subject empty.
  3. Attach a non-empty `.txt` file (e.g., `note.txt` containing text) and click **Send**.
- **Expected:** Validation errors `"Subject is required"` and `"File should be empty."` are displayed.
- **Actual:** Only `"Subject is required"` appears; no `"File should be empty."` error is shown for the non-empty attachment.
- **Detected by:** `tests/ui/test_contact_ai.py::test_contact_missing_subject_and_non_empty_file_shows_errors`
- **Evidence:** `docs/screenshots/BUG-009.png`, trace in artifact `report-buggy`
- **Notes:** None.

---

## Không tính (Phân loại các test đỏ do khác môi trường / dữ liệu / trùng lỗi)

| Test | Phân loại | Lý do |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | Khác môi trường | Bản BUGGY (`sprint5-with-bugs`) không hỗ trợ endpoint `/carts` (trả về `404 Resource not found`). |
| `tests/ui/test_ui_features.py::test_account_page_logged_in_shows_user_menu` | Khác môi trường | BUGGY lưu auth token trong `sessionStorage` thay vì `localStorage`, nên `storage_state` không giữ phiên đăng nhập. |
| `tests/ui/test_ui_features.py::test_catalogue_larger_than_one_page_shows_next_page_button` | Khác môi trường (locator) | Giao diện BUGGY vẫn hiển thị phân trang (`page 1..3`, `Next page »`), nhưng thiếu thuộc tính `data-test="pagination-next"`. |
| `tests/ui/test_ui_features.py::test_cart_continue_shopping_returns_to_home` | Khác môi trường (locator) | Giao diện giỏ hàng trên BUGGY thiếu nút/thuộc tính `data-test="continue-shopping"` (`Timeout 30000ms`). |
| `tests/bdd/test_cart_bdd.py::test_add_product_to_cart_calculates_line_total_and_cart_total` | Trùng lỗi (BUG-003 / BUG-004) | Đỏ do cùng nguyên nhân lỗi tính tiền giỏ hàng `$0.00` và toast lỗi khi thêm sản phẩm. |
| `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly` | Trùng lỗi (BUG-002) | Đỏ do cùng lỗi chính tả `"Contakt"` / `"Serch"`. |
| `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` | Trùng lỗi (BUG-008) | Đỏ do cùng nguyên nhân không render thông báo `no-results` khi danh sách rỗng. |
