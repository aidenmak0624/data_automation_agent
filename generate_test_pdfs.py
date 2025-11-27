from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def create_invoice_pdf(company_name, filename):
    """Create a sample invoice PDF"""
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Company header
    c.setFont("Helvetica-Bold", 20)
    c.drawString(50, height - 50, company_name)
    
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, "123 Business Street")
    c.drawString(50, height - 100, "New York, NY 10001")
    c.drawString(50, height - 120, "Phone: (555) 123-4567")
    
    # Invoice title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 170, "INVOICE")
    
    # Invoice details
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 200, "Invoice #: INV-2024-001")
    c.drawString(50, height - 220, "Date: January 15, 2024")
    c.drawString(50, height - 240, "Due Date: February 15, 2024")
    
    # Customer info
    c.drawString(50, height - 280, "Bill To:")
    c.drawString(50, height - 300, "John Customer")
    c.drawString(50, height - 320, "456 Client Avenue")
    c.drawString(50, height - 340, "Boston, MA 02101")
    
    # Items
    c.drawString(50, height - 380, "Description")
    c.drawString(300, height - 380, "Quantity")
    c.drawString(400, height - 380, "Price")
    c.drawString(500, height - 380, "Total")
    
    c.line(50, height - 385, 550, height - 385)
    
    c.drawString(50, height - 410, "Professional Services")
    c.drawString(300, height - 410, "10 hours")
    c.drawString(400, height - 410, "$150.00")
    c.drawString(500, height - 410, "$1,500.00")
    
    c.drawString(50, height - 430, "Consulting Fee")
    c.drawString(300, height - 430, "1")
    c.drawString(400, height - 430, "$500.00")
    c.drawString(500, height - 430, "$500.00")
    
    # Total
    c.line(400, height - 450, 550, height - 450)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(400, height - 470, "Total Due:")
    c.drawString(500, height - 470, "$2,000.00")
    
    c.save()
    print(f"✅ Created: {filename}")

def create_contract_pdf(company_name, filename):
    """Create a sample contract PDF"""
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 18)
    c.drawString(200, height - 50, "SERVICE AGREEMENT")
    
    # Date
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 100, "Date: January 1, 2024")
    
    # Parties
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 140, "Between:")
    
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 160, f"{company_name}")
    c.drawString(50, height - 180, "123 Business Street, New York, NY 10001")
    c.drawString(50, height - 200, "(hereinafter referred to as 'Service Provider')")
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 240, "And:")
    
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 260, "Client Corporation")
    c.drawString(50, height - 280, "789 Customer Road, Los Angeles, CA 90001")
    c.drawString(50, height - 300, "(hereinafter referred to as 'Client')")
    
    # Terms
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 340, "Terms and Conditions:")
    
    c.setFont("Helvetica", 10)
    terms = [
        "1. The Service Provider agrees to provide consulting services to the Client.",
        "2. Services will be provided for a period of 6 months starting January 1, 2024.",
        "3. Payment terms: Net 30 days from invoice date.",
        "4. Either party may terminate this agreement with 30 days written notice.",
        "5. This agreement is governed by the laws of the State of New York."
    ]
    
    y_position = height - 360
    for term in terms:
        c.drawString(50, y_position, term)
        y_position -= 20
    
    # Signatures
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, 150, f"{company_name}")
    c.line(50, 145, 250, 145)
    c.setFont("Helvetica", 9)
    c.drawString(50, 130, "Authorized Signature")
    
    c.setFont("Helvetica-Bold", 11)
    c.drawString(350, 150, "Client Corporation")
    c.line(350, 145, 550, 145)
    c.setFont("Helvetica", 9)
    c.drawString(350, 130, "Authorized Signature")
    
    c.save()
    print(f"✅ Created: {filename}")

def create_report_pdf(company_name, filename):
    """Create a sample report PDF"""
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 22)
    c.drawString(150, height - 50, "QUARTERLY REPORT")
    
    # Company info
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 100, company_name)
    
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 120, "Q4 2024 Financial Report")
    c.drawString(50, height - 140, "Prepared by: Finance Department")
    c.drawString(50, height - 160, "Date: December 31, 2024")
    
    # Executive Summary
    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, height - 200, "Executive Summary")
    
    c.setFont("Helvetica", 10)
    summary = [
        "This quarterly report provides an overview of our financial performance for Q4 2024.",
        "Key highlights include:",
        "• Revenue increased by 15% compared to Q3 2024",
        "• Operating expenses decreased by 5%",
        "• Net profit margin improved to 12%",
        "• Customer satisfaction scores reached 92%"
    ]
    
    y_position = height - 220
    for line in summary:
        c.drawString(50, y_position, line)
        y_position -= 18
    
    # Financial Metrics
    c.setFont("Helvetica-Bold", 13)
    c.drawString(50, height - 350, "Key Financial Metrics")
    
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 380, "Revenue: $5,250,000")
    c.drawString(50, height - 400, "Operating Costs: $3,150,000")
    c.drawString(50, height - 420, "Net Income: $630,000")
    c.drawString(50, height - 440, "Cash Flow: $1,200,000")
    
    # Footer
    c.setFont("Helvetica", 8)
    c.drawString(50, 50, f"© 2024 {company_name}. All rights reserved.")
    c.drawString(450, 50, "Page 1 of 1")
    
    c.save()
    print(f"✅ Created: {filename}")

def create_letter_pdf(company_name, filename):
    """Create a sample business letter PDF"""
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Letterhead
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, company_name)
    
    c.setFont("Helvetica", 9)
    c.drawString(50, height - 70, "123 Business Street | New York, NY 10001")
    c.drawString(50, height - 85, "Phone: (555) 123-4567 | Email: info@company.com")
    
    c.line(50, height - 95, 550, height - 95)
    
    # Date
    c.setFont("Helvetica", 11)
    c.drawString(50, height - 130, "January 20, 2024")
    
    # Recipient
    c.drawString(50, height - 170, "Mr. John Smith")
    c.drawString(50, height - 185, "ABC Corporation")
    c.drawString(50, height - 200, "456 Client Street")
    c.drawString(50, height - 215, "Boston, MA 02101")
    
    # Subject
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, height - 250, "Re: Partnership Proposal")
    
    # Body
    c.setFont("Helvetica", 11)
    body = [
        "Dear Mr. Smith,",
        "",
        "We are pleased to present this partnership proposal between our organizations.",
        "Our company has been a leader in technology solutions for over 15 years, serving",
        "Fortune 500 companies across multiple industries.",
        "",
        "We believe that a strategic partnership between our companies would create",
        "significant value for both organizations. Our proposal includes:",
        "",
        "• Joint product development initiatives",
        "• Shared market expansion opportunities",
        "• Combined technical expertise and resources",
        "",
        "We would welcome the opportunity to discuss this proposal in detail at your",
        "earliest convenience. Please feel free to contact me directly.",
        "",
        "Sincerely,",
    ]
    
    y_position = height - 280
    for line in body:
        c.drawString(50, y_position, line)
        y_position -= 18
    
    # Signature
    c.setFont("Helvetica-Bold", 11)
    c.drawString(50, y_position - 40, "Jane Doe")
    c.drawString(50, y_position - 55, "Chief Executive Officer")
    c.drawString(50, y_position - 70, company_name)
    
    c.save()
    print(f"✅ Created: {filename}")

# Create test PDFs directory
os.makedirs("test_pdfs", exist_ok=True)

# Generate sample PDFs for different companies
companies = [
    "TechCorp Solutions Inc.",
    "Global Finance Group",
    "Acme Manufacturing Co.",
    "Digital Marketing Pro",
    "Healthcare Systems Ltd."
]

print("🔄 Generating test PDFs...\n")

for i, company in enumerate(companies, 1):
    # Create different document types for each company
    create_invoice_pdf(company, f"test_pdfs/{i}_invoice_{company.replace(' ', '_').replace('.', '')}.pdf")
    create_contract_pdf(company, f"test_pdfs/{i}_contract_{company.replace(' ', '_').replace('.', '')}.pdf")
    create_report_pdf(company, f"test_pdfs/{i}_report_{company.replace(' ', '_').replace('.', '')}.pdf")
    create_letter_pdf(company, f"test_pdfs/{i}_letter_{company.replace(' ', '_').replace('.', '')}.pdf")
    print()

print("✅ All test PDFs generated successfully!")
print(f"📁 Location: {os.path.abspath('test_pdfs')}")
print(f"📄 Total files: {len(os.listdir('test_pdfs'))}")
