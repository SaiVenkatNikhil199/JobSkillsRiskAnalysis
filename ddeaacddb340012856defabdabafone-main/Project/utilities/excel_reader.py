# import openpyxl

# class ExcelReader:
#     def __init__(self,file_path):
#         self.path = file_path
#         self.workbook = openpyxl.load_workbook(self.path)

#     def get_cell(self,sheetname,row,col):
#         sheet = self.workbook[sheetname]
#         return sheet.cell(row=row,column=col).value
import openpyxl

class ExcelReader:
    def __init__(self, file_path):
        '''
        Method Name : __init__
        Author Name : Vivek Kasala
        Description : Initializes the ExcelReader by loading the workbook from the given file path.
        Parameters  : file_path (str) - Path to the Excel file
        Return Type : None
        '''
        self.path = file_path
        try:
            # Attempt to load the workbook from the given file path
            self.workbook = openpyxl.load_workbook(self.path)
        
        except Exception as e:
            # Handle any other unexpected errors while loading the workbook
            raise Exception("Error"+str(e))
    def get_cell(self, sheetname, row, col):
        '''
        Method Name : get_cell
        Author Name : Vivek Kasala
        Description : Retrieves the value of a cell from the specified sheet, row, and column.
        Parameters  : sheetname (str), row (int), col (int)
        Return Type : str/int/float/None - Value of the cell
        '''
        try:
            # Ensure workbook is loaded before accessing sheets
            
            
            # Access the sheet by name
            sheet = self.workbook[sheetname]
            
            # Return the value of the specified cell
            return sheet.cell(row=row, column=col).value
        
        except Exception as e:
            # Handle any other unexpected errors while accessing the cell
            raise Exception("Error"+str(e))
