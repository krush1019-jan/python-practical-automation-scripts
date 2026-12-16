import openpyxl
from openpyxl.styles import Font
from openpyxl.chart import BarChart, Reference

# Load existing Excel file
wb = openpyxl.load_workbook("Employee.xlsx")
ws = wb.active

# Add new column headings
ws["E1"] = "Gross Salary"
ws["F1"] = "Deductions"
ws["G1"] = "Net Salary"

# Calculate salary
for i in range(2, ws.max_row + 1):

    # Gross Salary
    ws[f"E{i}"] = f"=C{i}+D{i}"

    # Deductions (10% of Gross Salary)
    ws[f"F{i}"] = f"=E{i}*10%"

    # Net Salary
    ws[f"G{i}"] = f"=E{i}-F{i}"

# Apply bold font and font color to headings
for cell in ws[1]:
    cell.font = Font(bold=True, size=12, color="0000FF")

# Adjust column widths
for col in ws.columns:
    max_length = 0
    column = col[0].column_letter

    for cell in col:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))

    ws.column_dimensions[column].width = max_length + 5

# Adjust row heights
for i in range(1, ws.max_row + 1):
    ws.row_dimensions[i].height = 25

# Create Column Chart
chart = BarChart()
chart.type = "col"
chart.title = "Employee Net Salary"
chart.x_axis.title = "Employee Name"
chart.y_axis.title = "Net Salary"

values = Reference(ws, min_col=7, min_row=1,
                   max_row=ws.max_row)

names = Reference(ws, min_col=2, min_row=2,
                  max_row=ws.max_row)

chart.add_data(values, titles_from_data=True)
chart.set_categories(names)

ws.add_chart(chart, "I2")

# Save updated Excel file
wb.save("Employee_Salary.xlsx")

# Read and display employee records
for row in ws.iter_rows(values_only=True):
    print(row)

print("Employee Salary file created successfully!")
