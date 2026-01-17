from PySide6.QtWidgets import *
from ui_window import Ui_MainWindow
import sqlite3
import os
def get_db_path():
    db_path = os.path.join(
        os.getenv("LOCALAPPDATA"),
        "ShopSoftware",
        "shop.db"
    )
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return db_path
class Window(QMainWindow,Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Shop Software")
        self.widget.setHidden(True)

        #Moving to Different Pages
        self.dashboard_btn_1.clicked.connect(self.show_dashboard)
        self.dashboard_btn_2.clicked.connect(self.show_dashboard)
        self.store_btn_1.clicked.connect(self.show_store)
        self.store_btn_2.clicked.connect(self.show_store)
        self.supplier_btn_1.clicked.connect(self.show_supplier)
        self.supplier_btn_2.clicked.connect(self.show_supplier)
        self.report_btn_1.clicked.connect(self.show_report)
        self.report_btn_2.clicked.connect(self.show_report)
        self.budget_btn_1.clicked.connect(self.show_budget)
        self.budget_btn_2.clicked.connect(self.show_budget) 
        self.transaction_btn_1.clicked.connect(self.show_transaction)
        self.transaction_btn_2.clicked.connect(self.show_transaction)
        self.expenses_btn_1.clicked.connect(self.show_expense)
        self.expenses_btn_2.clicked.connect(self.show_expense)
        self.customer_btn_1.clicked.connect(self.show_customer)
        self.customer_btn_2.clicked.connect(self.show_customer)

        #Store page
        self.add_item_btn.clicked.connect(self.add_item)
        self.view_items_btn.clicked.connect(self.view_items)
        self.remove_item_btn.clicked.connect(self.remove_item)
        self.store_table_search.textChanged.connect(self.search_store)

        #Supplier page
        self.add_supplier_btn.clicked.connect(self.add_supplier)
        self.view_suppliers_btn.clicked.connect(self.view_suppliers)
        self.remove_supplier_btn.clicked.connect(self.remove_supplier)
        self.store_line_20.textChanged.connect(self.search_supplier)

        #Report page
        self.add_report_btn.clicked.connect(self.add_report)
        self.view_reports_btn.clicked.connect(self.view_reports)
        self.remove_report_btn.clicked.connect(self.remove_report)
        self.report_search_line.textChanged.connect(self.search_report)

        #Budget page
        self.add_budget_btn.clicked.connect(self.add_budget)
        self.view_budgets_btn.clicked.connect(self.view_budget)
        self.remove_budget_btn.clicked.connect(self.remove_budget)
        self.budget_search_line.textChanged.connect(self.search_budget)

        #Transaction page
        self.add_transaction_btn.clicked.connect(self.add_transaction)
        self.view_transactions_btn.clicked.connect(self.view_transaction)
        self.remove_transaction_btn.clicked.connect(self.remove_transaction)
        self.search_transaction_line.textChanged.connect(self.search_transaction)

        #Expenses page
        self.add_expense_btn.clicked.connect(self.add_expense)
        self.view_expenses_btn.clicked.connect(self.view_expense)
        self.remove_expense_btn.clicked.connect(self.remove_expense)
        self.expense_search_line.textChanged.connect(self.search_expense)

        #Customer page
        self.add_demand_btn.clicked.connect(self.add_demand)
        self.view_demands_btn.clicked.connect(self.view_demands)
        self.remove_demand_btn.clicked.connect(self.remove_demand)
        self.customer_line_8.textChanged.connect(self.search_demand)

        #Dashboard page
        self.show_store_btn.clicked.connect(self.show_store_dashboard)
        self.show_supplier_btn.clicked.connect(self.show_supplier_dashboard)
        self.show_report_btn.clicked.connect(self.show_report_dashboard)
        self.show_budget_btn.clicked.connect(self.show_budget_dashboard)
        self.show_transactions_btn.clicked.connect(self.show_transaction_dashboard)
        self.show_expenses_btn.clicked.connect(self.show_expense_dashboard)
        self.show_demands_bnt.clicked.connect(self.show_customer_dashboard)


    def show_dashboard(self):
        self.stackedWidget.setCurrentIndex(0)
    def show_store(self):
        self.stackedWidget.setCurrentIndex(2)
    def show_supplier(self):
        self.stackedWidget.setCurrentIndex(1)   
    def show_report(self):
        self.stackedWidget.setCurrentIndex(3)
    def show_budget(self):
        self.stackedWidget.setCurrentIndex(4)
    def show_transaction(self):
        self.stackedWidget.setCurrentIndex(5)   
    def show_expense(self):
        self.stackedWidget.setCurrentIndex(6)
    def show_customer(self):
        self.stackedWidget.setCurrentIndex(7)
    
    #create database connection
    def create_connection(self):
        self.connection=sqlite3.connect(get_db_path())
        return self.connection

    def add_item(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS store(
                          Item_Name TEXT,
                          Item_ID TEXT PRIMARY KEY,
                          Quantity INTEGER,
                          Barcode TEXT,
                          Supplier TEXT,
                          Supplier_ID TEXT,
                          Cost_Price INTEGER,
                          Selling_Price INTEGER,
                          Profit INTEGER,
                          Date TEXT,
                          Time TEXT,
                          Review TEXT
                          )""")
        self.add_items=[self.store_line_1.text(),
                        self.store_line_2.text(),
                        self.store_line_3.text(),
                        self.store_line_4.text(),
                        self.store_line_5.text(),
                        self.store_line_6.text(),
                        self.store_line_7.text(),
                        self.store_line_8.text(),
                        self.store_line_9.text(),
                        self.store_line_10.text(),
                        self.store_line_11.text(),
                        self.store_line_12.text()
                        ]
        self.crsr.execute("INSERT INTO store VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",self.add_items)
        self.store_line_1.clear()
        self.store_line_2.clear()
        self.store_line_3.clear()
        self.store_line_4.clear()
        self.store_line_5.clear()
        self.store_line_6.clear()
        self.store_line_7.clear()
        self.store_line_8.clear()
        self.store_line_9.clear()
        self.store_line_10.clear()
        self.store_line_11.clear()
        self.store_line_12.clear()
        self.connection.commit()
        self.connection.close()
    def view_items(self):
        self.crsr=self.create_connection().cursor()
        item_sqlquery="SELECT COUNT(*) FROM store"
        items_sqlquery="SELECT * FROM store"
        self.crsr.execute(item_sqlquery)
        result=self.crsr.fetchone()
        self.store_table.setRowCount(result[0])
        self.store_table.setColumnCount(12)
        self.store_table.setHorizontalHeaderLabels(['Item Name','Item_ID','Quantity','Barcode','Supplier','Supplier_ID','Cost_Price','Selling_Price','Profit','Date','Time','Review'])
        table_row=0
        #Usin for loop to display data in table
        for i in self.crsr.execute(items_sqlquery):
            self.store_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.store_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.store_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.store_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.store_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.store_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.store_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            self.store_table.setItem(table_row,7,QTableWidgetItem(str(i[7])))
            self.store_table.setItem(table_row,8,QTableWidgetItem(str(i[8])))
            self.store_table.setItem(table_row,9,QTableWidgetItem(str(i[9])))
            self.store_table.setItem(table_row,10,QTableWidgetItem(str(i[10])))
            self.store_table.setItem(table_row,11,QTableWidgetItem(str(i[11])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_item(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.store_table.currentRow()
        item_id=str(self.store_table.item(current_row,1).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM store WHERE Item_ID=?"
                self.crsr.execute(sqlquery,(item_id,))
        self.connection.commit()
        self.connection.close()
    def search_store(self):
        search_Id=self.store_table_search.text().strip()
        for row in range(self.store_table.rowCount()):
            item=self.store_table.item(row,1)
            if item and item.text() == search_Id:
                self.store_table.selectRow(row)
                self.store_table.scrollToItem(item)
                return
    def add_supplier(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS supplier(
            Name TEXT,
            Supplier_ID TEXT PRIMARY KEY,
            Product TEXT,
            Phone_Number INTEGER,
            Email TEXT,
            Address TEXT,
            Review TEXT
        )""")
        self.add_supplier_items=[
            self.supplier_line_1.text(),
            self.supplier_line_2.text(),
            self.supplier_line_3.text(),
            self.supplier_line_4.text(),
            self.supplier_line_5.text(),
            self.supplier_line_6.text(),
            self.supplier_line_7.text()
        ]
        self.crsr.execute("INSERT INTO supplier VALUES(?,?,?,?,?,?,?)",self.add_supplier_items)
        self.supplier_line_1.clear()
        self.supplier_line_2.clear()
        self.supplier_line_3.clear()
        self.supplier_line_4.clear()
        self.supplier_line_5.clear()
        self.supplier_line_6.clear()
        self.supplier_line_7.clear()
        self.connection.commit()
        self.connection.close()
    def view_suppliers(self):
        self.crsr=self.create_connection().cursor()
        supplier_sqlquery="SELECT COUNT(*) FROM supplier"
        suppliers_sqlquery="SELECT * FROM supplier"
        self.crsr.execute(supplier_sqlquery)
        result=self.crsr.fetchone()
        self.supplier_table.setRowCount(result[0])
        self.supplier_table.setColumnCount(7)
        self.supplier_table.setHorizontalHeaderLabels(['Name','Supplier_ID','Product','Phone_Number','Email','Address','Review'])
        table_row=0
        for i in self.crsr.execute(suppliers_sqlquery):
            self.supplier_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.supplier_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.supplier_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.supplier_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.supplier_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.supplier_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.supplier_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_supplier(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.supplier_table.currentRow()
        supplier_id=str(self.supplier_table.item(current_row,1).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM supplier WHERE Supplier_ID=?"
                self.crsr.execute(sqlquery,(supplier_id,))
        self.connection.commit()
        self.connection.close()
    def search_supplier(self):
        search_Id=self.store_line_20.text().strip()
        for row in range(self.supplier_table.rowCount()):
            item=self.supplier_table.item(row,1)
            if item and item.text() == search_Id:
                self.supplier_table.selectRow(row)
                self.supplier_table.scrollToItem(item)
                return
    def add_report(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS report(
            Item_Name TEXT,
            Item_ID TEXT PRIMARY KEY,
            Item_Sold INTEGER,
            Purchase_Price INTEGER,
            Selling_Price TEXT,
            Profit INTEGER,
            Final_Result TEXT,
            Review TEXT
        )""")
        self.add_report_items=[
            self.report_line_1.text(),
            self.report_line_2.text(),
            self.report_line_3.text(),
            self.report_line_4.text(),
            self.report_line_5.text(),
            self.report_line_6.text(),
            self.report_line_7.currentText(),
            self.report_line_8.text()
        ]
        self.crsr.execute("INSERT INTO report VALUES(?,?,?,?,?,?,?,?)",self.add_report_items)
        self.report_line_1.clear() 
        self.report_line_2.clear()
        self.report_line_3.clear()
        self.report_line_4.clear()
        self.report_line_5.clear()
        self.report_line_6.clear()
        #self.report_line_7.clear()
        self.report_line_8.clear()
        self.connection.commit()
        self.connection.close()
    def view_reports(self):
        self.crsr=self.create_connection().cursor()
        report_sqlquery="SELECT COUNT(*) FROM report"
        reports_sqlquery="SELECT * FROM report"
        self.crsr.execute(report_sqlquery)
        result=self.crsr.fetchone()
        self.report_table.setRowCount(result[0])
        self.report_table.setColumnCount(8)
        self.report_table.setHorizontalHeaderLabels(['Item Name','Item_ID','Item_Sold','Purchase_Price','Selling_Price','Profit','Final_Result','Review'])
        table_row=0
        for i in self.crsr.execute(reports_sqlquery):
            self.report_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.report_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.report_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.report_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.report_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.report_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.report_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            self.report_table.setItem(table_row,7,QTableWidgetItem(str(i[7])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_report(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.report_table.currentRow()
        item_id=str(self.report_table.item(current_row,1).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM report WHERE Item_ID=?"
                self.crsr.execute(sqlquery,(item_id,))
        self.connection.commit()
        self.connection.close()
    def search_report(self):
        search_Id=self.report_search_line.text().strip()
        for row in range(self.report_table.rowCount()):
            item=self.report_table.item(row,1)
            if item and item.text() == search_Id:
                self.report_table.selectRow(row)
                self.report_table.scrollToItem(item)
                return
    def add_budget(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS budget(
            Budget_Type TEXT,
            Budget_ID TEXT PRIMARY KEY,
            Current_Date TEXT,
            Budget_Month TEXT,
            Amount INTEGER,
            Remarks TEXT
        )""")
        self.add_budget_items=[
            self.budget_line_1.text(),
            self.budget_line_2.text(),
            self.budget_line_3.text(),
            self.budget_line_4.text(),
            self.budget_line_5.text(),
            self.budget_line_6.text()
        ]
        self.crsr.execute("INSERT INTO budget VALUES(?,?,?,?,?,?)",self.add_budget_items)
        self.budget_line_1.clear()
        self.budget_line_2.clear()
        self.budget_line_3.clear()
        self.budget_line_4.clear()
        self.budget_line_5.clear()
        self.budget_line_6.clear()
        self.connection.commit()
        self.connection.close()
    def view_budget(self):
        self.crsr=self.create_connection().cursor()
        budget_sqlquery="SELECT COUNT(*) FROM budget"
        budgets_sqlquery="SELECT * FROM budget"
        self.crsr.execute(budget_sqlquery)
        result=self.crsr.fetchone()
        self.budget_table.setRowCount(result[0])
        self.budget_table.setColumnCount(6)
        self.budget_table.setHorizontalHeaderLabels(['Budget_Type','Budget_ID','Current_Date','Budget_Month','Amount','Remarks'])
        table_row=0
        for i in self.crsr.execute(budgets_sqlquery):
            self.budget_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.budget_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.budget_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.budget_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.budget_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.budget_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_budget(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.budget_table.currentRow()
        budget_id=str(self.budget_table.item(current_row,1).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM budget WHERE Budget_ID=?"
                self.crsr.execute(sqlquery,(budget_id,))
        self.connection.commit()
        self.connection.close()
    def search_budget(self):
        search_Id=self.budget_search_line.text().strip()
        for row in range(self.budget_table.rowCount()):
            item=self.budget_table.item(row,1)
            if item and item.text() == search_Id:
                self.budget_table.selectRow(row)
                self.budget_table.scrollToItem(item)
                return
    def add_transaction(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS transactions(
            Transaction_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Transaction_For TEXT,
            From_Account TEXT,
            To_Account TEXT,
            Date TEXT,
            Time TEXT,
            Transaction_Type TEXT,
            Amount INTEGER
        )""")
        self.add_transaction_items=[
            self.transaction_line_8.text(),
            self.transaction_line_1.text(),
            self.transaction_line_2.text(),
            self.transaction_line_3.text(),
            self.transaction_line_4.text(),
            self.transaction_line_5.text(),
            self.transaction_line_6.currentText(),
            self.transaction_line_7.text()
        ]
        self.crsr.execute("INSERT INTO transactions VALUES(?,?,?,?,?,?,?,?)",self.add_transaction_items)
        self.transaction_line_1.clear()
        self.transaction_line_2.clear()
        self.transaction_line_3.clear()
        self.transaction_line_4.clear()
        self.transaction_line_5.clear()
        self.transaction_line_7.clear()
        self.transaction_line_8.clear()
        self.connection.commit()
        self.connection.close()
    def view_transaction(self):
        self.crsr=self.create_connection().cursor()
        transaction_sqlquery="SELECT COUNT(*) FROM transactions"
        transactions_sqlquery="SELECT * FROM transactions"
        self.crsr.execute(transaction_sqlquery)
        result=self.crsr.fetchone()
        self.transaction_table.setRowCount(result[0])
        self.transaction_table.setColumnCount(8)
        self.transaction_table.setHorizontalHeaderLabels(['Transaction_ID','Transaction_For','From_Account','To_Account','Date','Time','Transaction_Type','Amount'])
        table_row=0
        for i in self.crsr.execute(transactions_sqlquery):
            self.transaction_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.transaction_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.transaction_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.transaction_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.transaction_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.transaction_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.transaction_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            self.transaction_table.setItem(table_row,7,QTableWidgetItem(str(i[7])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_transaction(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.transaction_table.currentRow()
        transaction_for=str(self.transaction_table.item(current_row,1).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM transactions WHERE Transaction_For=?"
                self.crsr.execute(sqlquery,(transaction_for,))
        self.connection.commit()
        self.connection.close()
    def search_transaction(self):
        search_Date=self.search_transaction_line.text().strip()
        for row in range(self.transaction_table.rowCount()):
            item=self.transaction_table.item(row,0)
            if item and item.text() == search_Date:
                self.transaction_table.selectRow(row)
                self.transaction_table.scrollToItem(item)
                return
    def add_expense(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS expenses(
            Expense_Name TEXT,
            Expense_Type TEXT,
            Expense_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Date TEXT,
            Supplier TEXT,
            Amount INTEGER
        )""")
        self.add_expense_items=[
            self.expense_line_1.text(),
            self.expense_line_2.text(),
            self.expense_line_6.text(),
            self.expense_line_3.text(),
            self.expense_line_4.text(),
            self.expense_line_5.text()
        ]
        self.crsr.execute("INSERT INTO expenses VALUES(?,?,?,?,?,?)",self.add_expense_items)
        self.expense_line_1.clear()
        self.expense_line_2.clear()
        self.expense_line_3.clear()
        self.expense_line_4.clear()
        self.expense_line_5.clear()
        self.expense_line_6.clear()
        self.connection.commit()
        self.connection.close()
    def view_expense(self):
        self.crsr=self.create_connection().cursor()
        expense_sqlquery="SELECT COUNT(*) FROM expenses"
        expenses_sqlquery="SELECT * FROM expenses"
        self.crsr.execute(expense_sqlquery)
        result=self.crsr.fetchone()
        self.expense_table.setRowCount(result[0])
        self.expense_table.setColumnCount(6)
        self.expense_table.setHorizontalHeaderLabels(['Expense_Name','Expense_Type','Expense_ID','Date','Supplier','Amount'])
        table_row=0
        for i in self.crsr.execute(expenses_sqlquery):
            self.expense_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.expense_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.expense_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.expense_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.expense_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.expense_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_expense(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.expense_table.currentRow()
        expense_id=str(self.expense_table.item(current_row,2).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM expenses WHERE Expense_ID=?"
                self.crsr.execute(sqlquery,(expense_id,))
        self.connection.commit()
        self.connection.close()
    def search_expense(self):
        search_Id=self.expense_search_line.text().strip()
        for row in range(self.expense_table.rowCount()):
            item=self.expense_table.item(row,2)
            if item and item.text() == search_Id:
                self.expense_table.selectRow(row)
                self.expense_table.scrollToItem(item)
                return
    def add_demand(self):
        self.crsr=self.create_connection().cursor()
        self.crsr.execute("""CREATE TABLE IF NOT EXISTS customer_demands(
            Item_Name TEXT,
            Item_Type TEXT,
            Demand_ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Reason INTEGER,
            Date TEXT,
            Popularity_Level TEXT,
            Feedback TEXT
        )""")
        self.add_demand_items=[
            self.customer_line_1.text(),
            self.customer_line_2.text(),
            self.customer_line_7.text(),
            self.customer_line_3.currentText(),
            self.customer_line_4.text(),
            self.customer_line_5.currentText(),
            self.customer_line_6.currentText()
        ]
        self.crsr.execute("INSERT INTO customer_demands VALUES(?,?,?,?,?,?,?)",self.add_demand_items)
        self.customer_line_1.clear()
        self.customer_line_2.clear()
        self.customer_line_4.clear()
        self.customer_line_7.clear()
        self.connection.commit()
        self.connection.close()
    def view_demands(self):
        self.crsr=self.create_connection().cursor()
        demand_sqlquery="SELECT COUNT(*) FROM customer_demands"
        demands_sqlquery="SELECT * FROM customer_demands"
        self.crsr.execute(demand_sqlquery)
        result=self.crsr.fetchone()
        self.customer_table.setRowCount(result[0])
        self.customer_table.setColumnCount(7)
        self.customer_table.setHorizontalHeaderLabels(['Item_Name','Item_Type','Demand_ID','Reason','Date','Popularity_Level','Feedback'])
        table_row=0
        for i in self.crsr.execute(demands_sqlquery):
            self.customer_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.customer_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.customer_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.customer_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.customer_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.customer_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.customer_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def remove_demand(self):
        self.crsr=self.create_connection().cursor()
        current_row=self.customer_table.currentRow()
        demand_id=str(self.customer_table.item(current_row,2).text())
        if current_row<0:
            warning=QMessageBox.warning(self,'Warning','Please select a record to remove')
        else:
            question=QMessageBox.question(self,'Conformation','Are you sure you want to delete this record?',QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if question==QMessageBox.StandardButton.Yes:
                sqlquery="DELETE FROM customer_demands WHERE Demand_ID=?"
                self.crsr.execute(sqlquery,(demand_id,))
        self.connection.commit()
        self.connection.close()
    def search_demand(self):
        search_Id=self.customer_line_8.text().strip()
        for row in range(self.customer_table.rowCount()):
            item=self.customer_table.item(row,2)
            if item and item.text() == search_Id:
                self.customer_table.selectRow(row)
                self.customer_table.scrollToItem(item)
                return
    def show_store_dashboard(self):
        self.crsr=self.create_connection().cursor()
        item_sqlquery="SELECT COUNT(*) FROM store"
        items_sqlquery="SELECT * FROM store"
        self.crsr.execute(item_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(12)
        self.dashboard_table.setHorizontalHeaderLabels(['Item Name','Item_ID','Quantity','Barcode','Supplier','Supplier_ID','Cost_Price','Selling_Price','Profit','Date','Time','Review'])
        table_row=0
        #Usin for loop to display data in table
        for i in self.crsr.execute(items_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.dashboard_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            self.dashboard_table.setItem(table_row,7,QTableWidgetItem(str(i[7])))
            self.dashboard_table.setItem(table_row,8,QTableWidgetItem(str(i[8])))
            self.dashboard_table.setItem(table_row,9,QTableWidgetItem(str(i[9])))
            self.dashboard_table.setItem(table_row,10,QTableWidgetItem(str(i[10])))
            self.dashboard_table.setItem(table_row,11,QTableWidgetItem(str(i[11])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def show_supplier_dashboard(self):
        self.crsr=self.create_connection().cursor()
        supplier_sqlquery="SELECT COUNT(*) FROM supplier"
        suppliers_sqlquery="SELECT * FROM supplier"
        self.crsr.execute(supplier_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(7)
        self.dashboard_table.setHorizontalHeaderLabels(['Name','Supplier_ID','Product','Phone_Number','Email','Address','Review'])
        table_row=0
        for i in self.crsr.execute(suppliers_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.dashboard_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def show_report_dashboard(self):
        self.crsr=self.create_connection().cursor()
        report_sqlquery="SELECT COUNT(*) FROM report"
        reports_sqlquery="SELECT * FROM report"
        self.crsr.execute(report_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(8)
        self.dashboard_table.setHorizontalHeaderLabels(['Item Name','Item_ID','Item_Sold','Purchase_Price','Selling_Price','Profit','Final_Result','Review'])
        table_row=0
        for i in self.crsr.execute(reports_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.dashboard_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            self.dashboard_table.setItem(table_row,7,QTableWidgetItem(str(i[7])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def show_budget_dashboard(self):
        self.crsr=self.create_connection().cursor()
        budget_sqlquery="SELECT COUNT(*) FROM budget"
        budgets_sqlquery="SELECT * FROM budget"
        self.crsr.execute(budget_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(6)
        self.dashboard_table.setHorizontalHeaderLabels(['Budget_Type','Budget_ID','Current_Date','Budget_Month','Amount','Remarks'])
        table_row=0
        for i in self.crsr.execute(budgets_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def show_transaction_dashboard(self):
        self.crsr=self.create_connection().cursor()
        transaction_sqlquery="SELECT COUNT(*) FROM transactions"
        transactions_sqlquery="SELECT * FROM transactions"
        self.crsr.execute(transaction_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(8)
        self.dashboard_table.setHorizontalHeaderLabels(['Transaction_ID','Transaction_For','From_Account','To_Account','Date','Time','Transaction_Type','Amount'])
        table_row=0
        for i in self.crsr.execute(transactions_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.dashboard_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            self.dashboard_table.setItem(table_row,7,QTableWidgetItem(str(i[7])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def show_expense_dashboard(self):
        self.crsr=self.create_connection().cursor()
        expense_sqlquery="SELECT COUNT(*) FROM expenses"
        expenses_sqlquery="SELECT * FROM expenses"
        self.crsr.execute(expense_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(6)
        self.dashboard_table.setHorizontalHeaderLabels(['Expense_Name','Expense_Type','Expense_ID','Date','Supplier','Amount'])
        table_row=0
        for i in self.crsr.execute(expenses_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
    def show_customer_dashboard(self):
        self.crsr=self.create_connection().cursor()
        demand_sqlquery="SELECT COUNT(*) FROM customer_demands"
        demands_sqlquery="SELECT * FROM customer_demands"
        self.crsr.execute(demand_sqlquery)
        result=self.crsr.fetchone()
        self.dashboard_table.setRowCount(result[0])
        self.dashboard_table.setColumnCount(7)
        self.dashboard_table.setHorizontalHeaderLabels(['Item_Name','Item_Type','Demand_ID','Reason','Date','Popularity_Level','Feedback'])
        table_row=0
        for i in self.crsr.execute(demands_sqlquery):
            self.dashboard_table.setItem(table_row,0,QTableWidgetItem(str(i[0])))
            self.dashboard_table.setItem(table_row,1,QTableWidgetItem(str(i[1])))
            self.dashboard_table.setItem(table_row,2,QTableWidgetItem(str(i[2])))
            self.dashboard_table.setItem(table_row,3,QTableWidgetItem(str(i[3])))
            self.dashboard_table.setItem(table_row,4,QTableWidgetItem(str(i[4])))
            self.dashboard_table.setItem(table_row,5,QTableWidgetItem(str(i[5])))
            self.dashboard_table.setItem(table_row,6,QTableWidgetItem(str(i[6])))
            table_row+=1
        self.connection.commit()
        self.connection.close()
