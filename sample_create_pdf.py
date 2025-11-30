from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

c = canvas.Canvas("sample.pdf", pagesize=letter)
text = c.beginText(40, 750)
text.setFont("Times-Roman", 12)
text.textLine("Sample PDF for RAG Chatbot testing")
text.textLine("")
text.textLine("This PDF contains a short paragraph about the Python programming language.")
text.textLine("")
text.textLine("Python is an interpreted, high-level and general-purpose programming language.")
text.textLine("Its design philosophy emphasizes code readability with its notable use of significant whitespace.")
text.textLine("")
text.textLine("You can ask the chatbot questions about Python from this document.")
c.drawText(text)
c.showPage()
c.save()
print('sample.pdf created')