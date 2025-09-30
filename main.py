from fpdf import FPDF
import pandas as pd

pdf = FPDF(orientation='p' , unit='mm' , format="A4")
df = pd.read_csv("topics.csv")

for index , item in df.iterrows() :

    # Set Header
    pdf.add_page()
    pdf.set_font(family='Times' , style="B" , size=24)
    pdf.set_text_color( 100 , 100 , 100 )           # the three numbers are for RGB
    pdf.cell(w=0 , h=12 , ln=1 , txt=item["Topic"])
    x = 10

    for j in range(24) :
        pdf.line( 10 , 20 + x , 200 , 20 + x )       # the four numbers are for X1 , Y1 , X2 , Y2 respectively 
        x += 10

    # Set Footer
    pdf.ln(242) 
    pdf.set_font(style='B' , size=12 , family='Times')
    pdf.set_text_color( 180 , 180 , 180 )
    pdf.cell( w=0 , txt=item["Topic"]  , h=10 , align='R' )


    for i in range(item["Pages"] - 1) :
        pdf.add_page()
        # Set Footer
        pdf.ln(254) 
        pdf.set_font(style='B' , size=12 , family='Times')
        pdf.set_text_color( 180 , 180 , 180 )
        pdf.cell( w=0 , txt=item["Topic"]  , h=10 , align='R' )
        y = 10
        
        for j in range(24) :
            pdf.line( 10 , 20 + y , 200 , 20 + y )       # the four numbers are for X1 , Y1 , X2 , Y2 respectively 
            y += 10



pdf.output("output.pdf")