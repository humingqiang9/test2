import random
import string
import os

# VBA macro code for formatting Excel sheets
vba_code = '''Sub FormatExcelSheet()
    ' Declare variables
    Dim ws As Worksheet
    Dim lastRow As Long
    Dim lastCol As Long
    
    ' Set the active worksheet
    Set ws = ActiveSheet
    
    ' Find the last row and column with data
    lastRow = ws.Cells(ws.Rows.Count, 1).End(xlUp).Row
    lastCol = ws.Cells(1, ws.Columns.Count).End(xlToLeft).Column
    
    ' Format the header row
    With ws.Range(ws.Cells(1, 1), ws.Cells(1, lastCol))
        .Font.Bold = True
        .Font.Color = RGB(255, 255, 255)
        .Interior.Color = RGB(50, 50, 50)
        .HorizontalAlignment = xlCenter
    End With
    
    ' Add alternating row colors
    Dim i As Long
    For i = 2 To lastRow
        If i Mod 2 = 0 Then
            ws.Rows(i).Interior.Color = RGB(240, 240, 240)
        Else
            ws.Rows(i).Interior.Color = RGB(255, 255, 255)
        End If
    Next i
    
    ' Auto-fit columns
    ws.Columns.AutoFit
    
    ' Add borders to all cells with data
    With ws.Range(ws.Cells(1, 1), ws.Cells(lastRow, lastCol))
        .Borders.LineStyle = xlContinuous
        .Borders.Weight = xlThin
    End With
    
    ' Display a completion message
    MsgBox "Sheet formatting complete!", vbInformation
End Sub'''

# Generate a random filename
def generate_random_filename(length=8):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return f"{random_string}.vba"

# Save the VBA code to a file with a random name
filename = generate_random_filename()
with open(filename, 'w') as file:
    file.write(vba_code)

print(f"VBA macro saved to {filename}")