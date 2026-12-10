# Python Practical Exam Set 04B

This project contains a Streamlit pricing app and a standalone order-management example.

## Requirements

- Python 3
- Streamlit (for the pricing app)

Install Streamlit if needed:

```powershell
python -m pip install streamlit
```

## Run the pricing app

From the project directory, run:

```powershell
python -m streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) to open in your browser. The app calculates the final price after applying the selected seasonal discount.

The pricing example includes `Product`, `DiscountedProduct`, and `BulkDiscountProduct` classes. The current app interface uses `DiscountedProduct`.

## Run the order-management example

```powershell
python order_management.py
```

This script demonstrates regular and express orders, adding orders together, and clamping negative amounts to zero.
