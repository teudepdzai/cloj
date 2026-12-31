#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Meta cho 4 bai de THCS 2017 (VNOJ cvahn_decs2017_dd)."""

PROBLEMS = [
    {
        "slug": "dem_so",
        "title": "Bài 1. Đếm số",
        "desc": (
            "Cho hai số nguyên dương `n` và `k`, với `1 ≤ k < n`.\n\n"
            "Yêu cầu: Đếm xem trong các số nguyên từ `1` đến `n` có bao nhiêu số có đúng `k` ước số "
            "nguyên dương khác nhau."
        ),
        "inp": (
            "Tệp văn bản **CAU1.INP**: hai số nguyên dương `n` và `k` (`1 ≤ k < n ≤ 10^5`)."
        ),
        "out": (
            "Tệp văn bản **CAU1.OUT**: số lượng các số có đúng `k` ước số nguyên dương khác nhau."
        ),
        "constraints": (
            "- `1 ≤ k < n ≤ 10^5`."
        ),
        "samples": [(
            "8 4",
            "2",
        )],
        "time_limit": 1,
        "infile": "CAU1.INP",
        "outfile": "CAU1.OUT",
    },
    {
        "slug": "sieu_thi",
        "title": "Bài 2. Siêu thị",
        "desc": (
            "Siêu thị có chương trình khuyến mãi: khi mua `p` sản phẩm, nếu `p ≥ k` thì khách hàng "
            "không phải thanh toán tiền cho một sản phẩm có giá tiền nhỏ nhất. Ví dụ: với `k = 2`, khi "
            "mua 3 sản phẩm có giá lần lượt là `250, 1000, 200`, khách hàng không phải thanh toán tiền "
            "cho sản phẩm có giá `200` và chỉ phải trả tổng số tiền là `1250`.\n\n"
            "Một khách hàng cần mua `n` sản phẩm ở siêu thị và biết sản phẩm thứ `i` (`1 ≤ i ≤ n`) có "
            "giá tiền là `a_i`. Khách hàng có thể thực hiện mua `n` sản phẩm thành nhiều lần để được "
            "hưởng ưu đãi của siêu thị một cách có lợi nhất.\n\n"
            "Yêu cầu: Tìm tổng số tiền ít nhất mà khách hàng phải trả khi mua đủ `n` sản phẩm."
        ),
        "inp": (
            "Tệp văn bản **CAU2.INP**:\n"
            "- Dòng đầu chứa hai số nguyên `n` và `k` (`1 ≤ n ≤ 10^3`, `2 ≤ k ≤ 10^2`);\n"
            "- Dòng sau chứa `n` số nguyên dương `a_i` (`1 ≤ i ≤ n`), mỗi số không vượt quá `10^6`."
        ),
        "out": (
            "Tệp văn bản **CAU2.OUT**: tổng số tiền ít nhất mà khách hàng phải trả."
        ),
        "constraints": (
            "- `1 ≤ n ≤ 10^3`, `2 ≤ k ≤ 10^2`.\n"
            "- `1 ≤ a_i ≤ 10^6`."
        ),
        "samples": [(
            "5 2\n250 1000 100 3000 200",
            "3350",
        )],
        "time_limit": 1,
        "infile": "CAU2.INP",
        "outfile": "CAU2.OUT",
    },
    {
        "slug": "bien_doi_xau",
        "title": "Bài 3. Biến đổi xâu",
        "desc": (
            "Cho `n` xâu kí tự `s_1, s_2, ..., s_n` và một xâu mẫu `s` có cùng độ dài `d` chỉ gồm các "
            "chữ cái thường tiếng Anh. Một phép biến đổi xâu `(i, j, k)` thực hiện đổi chỗ kí tự thứ `k` "
            "của hai xâu `s_i` và `s_j` (`1 ≤ i < j ≤ n`, `1 ≤ k ≤ d`).\n\n"
            "Yêu cầu: Tìm số lượng ít nhất các phép biến đổi xâu cần thực hiện trên `n` xâu "
            "`s_1, s_2, ..., s_n` để nhận được xâu mẫu `s`."
        ),
        "inp": (
            "Tệp văn bản **CAU3.INP**:\n"
            "- Dòng đầu chứa số nguyên `n` (`2 ≤ n ≤ 100`);\n"
            "- Trong `n` dòng tiếp theo, dòng thứ `i` (`1 ≤ i ≤ n`) chứa xâu `s_i` gồm `d` chữ cái "
            "thường tiếng Anh (`2 ≤ d ≤ 100`);\n"
            "- Dòng cuối chứa xâu mẫu `s` gồm `d` chữ cái thường tiếng Anh."
        ),
        "out": (
            "Tệp văn bản **CAU3.OUT**: số lượng ít nhất các phép biến đổi xâu cần thực hiện. Trong "
            "trường hợp không có phương án tiến hành các phép biến đổi xâu trên `n` xâu "
            "`s_1, s_2, ..., s_n` để nhận được xâu mẫu `s` thì ghi số `-1`."
        ),
        "constraints": (
            "- `2 ≤ n ≤ 100`, `2 ≤ d ≤ 100`.\n"
            "- Các xâu chỉ gồm chữ cái thường tiếng Anh."
        ),
        "samples": [(
            "3\nabc\ncab\nbca\nacb",
            "2",
        )],
        "time_limit": 1,
        "infile": "CAU3.INP",
        "outfile": "CAU3.OUT",
    },
    {
        "slug": "duong_bang",
        "title": "Bài 4. Xây dựng đường băng",
        "desc": (
            "Thành phố Anpha dự định xây dựng sân bay trên một vùng đất mô tả bởi bản đồ hình chữ nhật "
            "được chia thành lưới các ô vuông gồm `m` hàng, `n` cột. Mỗi ô trên bản đồ chứa một số "
            "nguyên (đơn vị mét) là độ cao (so với mực nước biển) của một ô đất ngoài thực địa. Thành "
            "phố dự định thiết kế một đường băng cho sân bay nằm trọn vẹn trong bản đồ này. Để làm "
            "đường băng cần phải san phẳng một dãy các ô liền nhau tạo thành hình chữ nhật có chiều dài "
            "`≥ d` ô, chiều rộng `≥ r` ô và độ cao của mỗi ô là `h` mét. Chi phí để san phẳng các ô trên "
            "đường băng này bằng tổng độ chênh lệch giữa độ cao mỗi ô đã chọn so với `h`.\n\n"
            "Yêu cầu: Xác định chi phí nhỏ nhất để san phẳng các ô được chọn xây dựng đường băng."
        ),
        "inp": (
            "Tệp văn bản **CAU4.INP**:\n"
            "- Dòng đầu chứa hai số nguyên `m, n` (`2 ≤ m, n ≤ 500`);\n"
            "- Dòng thứ hai chứa ba số nguyên `d, r, h` (`1 ≤ r < d ≤ 300`, `1 ≤ h ≤ 10^4`);\n"
            "- Trong `m` dòng tiếp theo, dòng thứ `i` chứa `n` số nguyên mô tả độ cao các ô trong hàng "
            "thứ `i` của bản đồ, mỗi số có giá trị tuyệt đối không vượt quá `10^4`."
        ),
        "out": (
            "Tệp văn bản **CAU4.OUT**: chi phí nhỏ nhất để san phẳng các ô đã chọn. Trong trường hợp "
            "không có phương án xây dựng đường băng thì ghi số `-1`."
        ),
        "constraints": (
            "- `2 ≤ m, n ≤ 500`.\n"
            "- `1 ≤ r < d ≤ 300`, `1 ≤ h ≤ 10^4`.\n"
            "- `|a_ij| ≤ 10^4`."
        ),
        "samples": [(
            "5 6\n4 2 2\n3 4 2 4 3 3\n4 5 2 2 5 3\n1 4 3 2 5 4\n3 4 2 1 5 3\n3 4 2 3 1 5",
            "3",
        )],
        "time_limit": 1,
        "infile": "CAU4.INP",
        "outfile": "CAU4.OUT",
    },
]
