# Go 9x9 AI - Minimax Alpha-Beta

Ứng dụng chơi cờ vây 9x9 đơn giản bằng Python.

## Chức năng

- Người chơi đấu với AI
- Bàn cờ 9x9
- AI dùng Minimax
- Có cắt tỉa Alpha-Beta
- Có hàm heuristic đánh giá trạng thái bàn cờ
- Có kiểm tra thắng - thua
- Giao diện desktop bằng Tkinter

## Cách chạy

```bash
python main.py
```

## Cấu trúc thư mục

```text
go_9x9_ai_app/
│
├── main.py
├── game_logic.py
├── ai.py
├── requirements.txt
└── README.md
```

## Ký hiệu

- Người chơi: X
- AI: O
- Ô trống: .

## Cách tính thắng thua đơn giản

Game kết thúc khi:

- Bàn cờ đã đầy
- Hoặc cả người chơi và AI đều không còn nước đi hợp lệ

Khi kết thúc, chương trình tính điểm:

```text
Điểm = số quân trên bàn + số khí của các nhóm quân
```

Bên nào điểm cao hơn thì thắng.
