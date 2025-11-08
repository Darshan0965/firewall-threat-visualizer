import pandas as pd
from fpdf import FPDF

def export_to_excel():
    df = pd.read_csv("results.csv")
    df.to_excel("results.xlsx", index=False)

def export_to_pdf():
    df = pd.read_csv("results.csv")
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", '', 10)
    pdf.cell(200, 10, txt="AI Firewall Anomaly Report", ln=True, align='C')
    col_width = pdf.w / (len(df.columns) + 1)
    row_height = pdf.font_size + 1
    for col in df.columns:
        pdf.cell(col_width, row_height, col, border=1)
    pdf.ln(row_height)
    for _, row in df.iterrows():
        for item in row:
            pdf.cell(col_width, row_height, str(item), border=1)
        pdf.ln(row_height)
    pdf.output("results.pdf")

if __name__ == "__main__":
    export_to_excel()
    export_to_pdf()