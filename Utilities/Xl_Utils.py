import openpyxl
from openpyxl.styles import PatternFill

def getRowCount(file, sheet):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheet]
    return sheet.max_row

def getColumnCount(file, sheetname):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    return sheet.max_column

def readData(file, sheetname, rownum, columno):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    return sheet.cell(rownum, columno).value

def writeData(file, sheetname, rownum, columno, data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    sheet.cell(rownum, columno).value = data
    workbook.save(file)

def fill_green(file, sheetname, rownum, columnum):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    green_fill = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
    sheet.cell(rownum, columnum).fill = green_fill
    workbook.save(file)

def fill_red(file, sheetname, rownum, columnum):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetname]
    red_fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")
    sheet.cell(rownum, columnum).fill = red_fill
    workbook.save(file)