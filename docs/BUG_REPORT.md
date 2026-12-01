# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot),
and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `BASE_URL=https://with-bugs.practicesoftwaretesting.com API_URL=https://api-with-bugs.practicesoftwaretesting.com ROUTE_PREFIX=/# pytest --tracing retain-on-failure --screenshot only-on-failure`

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Authentication | Empty login form submits without displaying required field errors | Medium | `tests/ui/test_ui_features.py::test_login_empty_form_shows_required_errors` |
| BUG-002 | Header & Search UI | Header menu "Contact" and Search button misspelled as "Contakt" and "Serch" | Low | `tests/ui/test_smoke.py::test_search_keyword_shows_matching_products` |
| BUG-003 | Shopping Cart | Cart line total displays `$0.00` instead of `unit_price * quantity` | High | `tests/ui/test_ui_features.py::test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-004 | Product Detail | Adding product to cart displays error toast `"Oeps, something went wrong."` | High | `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge` |
| BUG-005 | Search API | `GET /products/search?q=wrench` returns unrelated products | High | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` |

---

## BUG-001 - Empty login form submits without displaying required field errors

- **Feature:** Authentication (Login)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/auth/login`.
  2. Leave both the Email and Password fields empty.
  3. Click the **Login** button (`data-test="login-submit"`).
- **Expected:** Validation error messages `"Email is required"` and `"Password is required"` appear below the respective input fields (as observed on PROD).
- **Actual:** No validation error messages (`data-test="email-error"` or `data-test="password-error"`) are displayed on the page.
- **Detected by:** `tests/ui/test_ui_features.py::test_login_empty_form_shows_required_errors`
- **Evidence:** `docs/screenshots/BUG-001.png`, trace in artifact `report-buggy` (`test-results/.../trace.zip`)
- **Notes:** None.

---

## BUG-002 - Header menu "Contact" and Search button misspelled as "Contakt" and "Serch"

- **Feature:** Navigation Header & Search Control
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open the home page `https://with-bugs.practicesoftwaretesting.com/#/`.
  2. Observe the **Contact** link in the top navigation bar.
  3. Observe the **Search** submit button next to the search input box on the left sidebar.
- **Expected:** Navigation link displays `"Contact"` and search button displays `"Search"`.
- **Actual:** Navigation link displays `"Contakt"` and search button displays `"Serch"`.
- **Detected by:** `tests/ui/test_smoke.py::test_search_keyword_shows_matching_products`
- **Evidence:** `docs/screenshots/BUG-002.png`, trace in artifact `report-buggy` (`test-results/.../trace.zip`)
- **Notes:** Typo on `"Contakt"` also appears across all pages sharing the header navigation bar.

---

## BUG-003 - Cart line total displays `$0.00` instead of `unit_price * quantity`

- **Feature:** Shopping Cart Calculation
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/` and select **Combination Pliers** (`$14.15`).
  2. Set quantity to `2` and click **Add to cart**.
  3. Open the shopping cart (`/#/checkout`) and inspect the line price for **Combination Pliers**.
- **Expected:** The line price equals `$28.30` (`$14.15 * 2`).
- **Actual:** The line price displays `$0.00` (`0.0`).
- **Detected by:** `tests/ui/test_ui_features.py::test_cart_line_price_equals_unit_price_times_quantity` (also fails `tests/bdd/test_cart_bdd.py`)
- **Evidence:** `docs/screenshots/BUG-003.png`, trace in artifact `report-buggy` (`test-results/.../trace.zip`)
- **Notes:** Multiple tests fail due to this single defect; counted as 1 bug.

---

## BUG-004 - Adding product to cart displays error toast `"Oeps, something went wrong."`

- **Feature:** Product Detail (Add to Cart)
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD)
- **Steps to reproduce:**
  1. Open `https://with-bugs.practicesoftwaretesting.com/#/` and click on **Claw Hammer** (or **Combination Pliers**).
  2. Set quantity to `3` and click **Add to cart**.
  3. Observe the toast notification message.
- **Expected:** Toast notification displays `"Product added to shopping cart."`.
- **Actual:** Danger toast notification displays `"Oeps, something went wrong."`.
- **Detected by:** `tests/ui/test_smoke.py::test_product_add_quantity_three_updates_cart_badge`
- **Evidence:** `docs/screenshots/BUG-004.png`, trace in artifact `report-buggy` (`test-results/.../trace.zip`)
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
- **Evidence:** Pytest API failure output (`AssertionError`) in `report-buggy.html` (artifact `report-buggy`)
- **Notes:** None.

---

## Không tính (Phân loại các test đỏ do khác môi trường / dữ liệu / trùng lỗi)

| Test | Phân loại | Lý do |
|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | Khác môi trường | Bản BUGGY (`sprint5-with-bugs`) không hỗ trợ endpoint `/carts` (trả về 404/lỗi API). |
| `tests/bdd/test_cart_bdd.py::test_add_product_to_cart_calculates_line_total_and_cart_total` | Trùng lỗi (BUG-003 / BUG-004) | Đỏ do cùng nguyên nhân lỗi tính tiền giỏ hàng `$0.00` và toast lỗi khi thêm sản phẩm. |
| `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` | Khác môi trường | Bản BUGGY gọi API `/products?between=price,1&page=1` hoặc có cơ chế render khác khi mock rỗng. |
