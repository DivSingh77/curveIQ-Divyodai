# Take-Home Assessment — In-Memory Cache with Pluggable Eviction & Observer Pattern

This project implements:

- **Task 1:** An in-memory cache with configurable eviction policies (LRU & FIFO)
- **Task 2:** A publish–subscribe notification system using the **Observer pattern**

---

## 🧩 Task 1: In-Memory Cache

### Features

- Efficient **O(1)** average `get` and `put`
- **Configurable eviction policies** — switch between LRU and FIFO easily
- Implemented using the **Strategy pattern**
- Extensible for new policies (LFU, Random, etc.)

### Run Demo

```bash
python -m src.demo
```

### Run Tests

```bash
python -m tests.test_cache
```

---

## 🧠 Task 2: Design Pattern (Observer)

A modular publish–subscribe system where modules can subscribe to document upload events.
See `Task2_DesignPattern.md` for full explanation and pseudo-code.

---

## 🏗️ Requirements

- Python **3.9+**
- No external libraries required

---

## 👤 Author

**Divyodai Singh Rathore**  
singhdivyodai@gmail.com
