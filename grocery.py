from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def generate_pdf(customer_name, items, subtotal, gst_amount, discount_amount, grand_total):
    file_name = "bill.pdf"
    pdf = canvas.Canvas(file_name, pagesize=letter)

    pdf.setTitle("Invoice")
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(200, 750, "Customer Invoice")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, 720, f"Customer Name: {customer_name}")

    pdf.drawString(50, 690, "------------------------------------------------------------")
    pdf.drawString(50, 670, "Item              Qty         Price         Total")
    pdf.drawString(50, 650, "------------------------------------------------------------")

    y = 630

    for item, qty, price, total in items:
        pdf.drawString(50, y, f"{item}")
        pdf.drawString(200, y, f"{qty}")
        pdf.drawString(280, y, f"{price}")
        pdf.drawString(360, y, f"{total}")
        y -= 20

    pdf.drawString(50, y, "------------------------------------------------------------")

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(300, y - 30, f"Subtotal: Rs {subtotal:.2f}")
    pdf.drawString(300, y - 50, f"GST: Rs {gst_amount:.2f}")
    pdf.drawString(300, y - 70, f"Discount: Rs {discount_amount:.2f}")
    pdf.drawString(300, y - 100, f"Grand Total: Rs {grand_total:.2f}")

    pdf.save()
    print("PDF generated successfully: bill.pdf")

def main():
    print("=== Billing System with GST & Discount ===")

    customer_name = input("Enter customer name: ")

    items = []
    subtotal = 0

    while True:
        item_name = input("Item name (or 'done' to finish): ")

        if item_name.lower() == "done":
            break

        qty = float(input("Quantity: "))
        price = float(input("Price per unit: "))

        total = qty * price
        subtotal += total

        items.append((item_name, qty, price, total))

    gst_percent = float(input("Enter GST %: "))
    discount_percent = float(input("Enter Discount %: "))

    gst_amount = subtotal * (gst_percent / 100)
    discount_amount = subtotal * (discount_percent / 100)

    grand_total = subtotal + gst_amount - discount_amount

    generate_pdf(customer_name, items, subtotal, gst_amount, discount_amount, grand_total)


if __name__ == "__main__":
    main()
