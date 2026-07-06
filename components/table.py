from locators.elements_locators import WebTablePageLocators
from selenium.webdriver.remote.webelement import WebElement

class Table:
    
    locators = WebTablePageLocators()

    def __init__(self, table: WebElement):
        self.table = table

    @property
    def data(self) -> list[list[str|int]]:
        data = []
        for row in self.table.find_elements(*self.locators.ROWS):
            cells = row.find_elements(*self.locators.CELLS)
            data.append([self.cell_value(cell) for cell in cells])
        return data
    
    @property
    def headers(self) -> list[str|int]:
        return [self.cell_value(cell) for cell in self.table.find_elements(*self.locators.HEADERS)]

    @property
    def footer(self) -> list[str|int]:
        footer_data = [self.cell_value(cell) for cell in self.table.find_elements(*self.locators.FOOTERS)]
        return footer_data if footer_data else None
    
    @property
    def rows(self) -> list[WebElement]:
        return self.table.find_elements(*self.locators.ROWS)

    @staticmethod
    def cell_value(cell: WebElement) -> str|int:
        value = cell.text.strip()
        try:
            return int(value)
        except ValueError:
            return value

    def row(self, row_num: int) -> list[str|int]:
        current_row = self.rows[row_num-1]
        return [self.cell_value(cell) for cell in current_row.find_elements(*self.locators.CELLS)]

    def column(self, col_num: int) -> list[str|int]:
        return [self.cell_value(self.cell(row_num, col_num)) for row_num in range(1, self.row_count+1)]

    def cell(self, row: int, col:int) -> WebElement: 
        return self.rows[row-1].find_elements(*self.locators.CELLS)[col-1]
    
    @property
    def row_count(self) -> int:
        return len(self.rows)
    
    @property
    def column_count(self) -> int:
        return len(self.table.find_elements(*self.locators.HEADERS))
    
    def get_row_num_by_value(self, value:str) -> int:
        for index, row in enumerate(self.data, start=1):
            if value in row:
                return index
        raise ValueError(f"No value '{value}' in table")

    def get_column_num_by_header(self, value:str) -> int:
        if value in self.headers:
            return self.headers.index(value)+1
        raise ValueError(f"No '{value}' header in table")
    
    def footer_cell(self, col_num:int) -> str|int:
        footer = self.footer
        if footer:
            return footer[col_num-1]



