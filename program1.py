def calculate_gst(base_price: float, gst_rate: float) -> tuple[float, float, float, float]:
    cgst_rate: float = gst_rate / 2
    sgst_rate: float = gst_rate / 2

    cgst_amount: float = (base_price * cgst_rate) / 100
    sgst_amount: float = (base_price * sgst_rate) / 100

    total_gst: float = cgst_amount + sgst_amount
    net_price: float = base_price + total_gst

    return cgst_amount, sgst_amount, total_gst, net_price

base_price = float(input("Enter the base price: "))
gst_rate = float(input("Enter the GST rate (%): "))

cgst_amount, sgst_amount, total_gst, net_price = calculate_gst(base_price, gst_rate)

print("\n--- GST Calculation ---")
print(f"Base Price: ₹{base_price}")
print(f"GST Rate: {gst_rate}% (CGST {gst_rate/2}%, SGST {gst_rate/2}%)")
print(f"CGST Amount: ₹{cgst_amount}")
print(f"SGST Amount: ₹{sgst_amount}")
print(f"Total GST: ₹{total_gst}")
print(f"Net Price (with GST): ₹{net_price}") 
