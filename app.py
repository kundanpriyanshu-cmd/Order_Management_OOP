# File: app.py
import streamlit as st


class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_final_price(self):
        return self.price


class DiscountedProduct(Product):
    def __init__(self, name, price, discount_pct):
        super().__init__(name, price)
        self.discount_pct = discount_pct

    def get_final_price(self):
        return self.price * (1.0 - self.discount_pct / 100.0)


class BulkDiscountProduct(Product):
    def __init__(self, name, price, quantity):
        super().__init__(name, price)
        self.quantity = quantity

    def get_final_price(self):
        discount = 0.10 if self.quantity >= 10 else 0.0
        return (self.price * self.quantity) * (1.0 - discount)


st.title("OOP Polymorphic Pricing Engine")
p_name = st.text_input("Product Name:", "Gaming Laptop")
price = st.number_input("Base Price (Rs.):", min_value=0.0, value=65000.0)
disc = st.slider("Seasonal Discount (%):", 0, 50, 15)

if st.button("Calculate Final Price"):
    item = DiscountedProduct(p_name, price, disc)
    st.info(
        f"Product: {item.name} | Base: Rs. {price:,.2f} | "
        f"Discount: {disc}% | Final Payable: Rs. {item.get_final_price():,.2f}"
    )