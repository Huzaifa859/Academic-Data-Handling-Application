# exam_management_tab.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox, QLineEdit, QComboBox,
                             QMenu, QAction, QInputDialog,QDialog)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QColor
from exam_dialog import ExamDialog
import traceback

class ExamManagementTab(QWidget):
    """Tab for managing exams with full CRUD"""
    refresh_requested = pyqtSignal()
    
    def __init__(self, db_handler):
        super().__init__()
        self.db_handler = db_handler
        self.init_ui()
        self.load_exams()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_exam_btn = QPushButton("Add New Exam")
        self.add_exam_btn.clicked.connect(self.add_exam)
        self.add_exam_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #10b981;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
        """)
        
        self.edit_exam_btn = QPushButton("Edit Exam")
        self.edit_exam_btn.clicked.connect(self.edit_exam)
        self.edit_exam_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #3b82f6;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)
        
        self.delete_exam_btn = QPushButton("Delete Exam")
        self.delete_exam_btn.clicked.connect(self.delete_exam)
        self.delete_exam_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #ef4444;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #dc2626;
            }
        """)
        
        self.view_grades_btn = QPushButton("View Grades")
        self.view_grades_btn.clicked.connect(self.view_exam_grades)
        self.view_grades_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #8b5cf6;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #7c3aed;
            }
        """)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_exams)
        
        # Search
        search_label = QLabel("Search:")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by exam name, type, or class...")
        self.search_input.textChanged.connect(self.search_exams)
        
        # Filter
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All Exams", "Scheduled", "Conducted", "Cancelled"])
        self.filter_combo.currentTextChanged.connect(self.filter_exams)
        
        toolbar.addWidget(self.add_exam_btn)
        toolbar.addWidget(self.edit_exam_btn)
        toolbar.addWidget(self.delete_exam_btn)
        toolbar.addWidget(self.view_grades_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_input)
        toolbar.addWidget(QLabel("Filter:"))
        toolbar.addWidget(self.filter_combo)
        
        layout.addLayout(toolbar)
        
        # Exams table
        self.exams_table = QTableWidget()
        self.exams_table.setColumnCount(9)
        self.exams_table.setHorizontalHeaderLabels([
            "Exam ID", "Exam Name", "Type", "Class", "Date", 
            "Total Marks", "Passing Marks", "Status", "Academic Year"
        ])
        self.exams_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.exams_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.exams_table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.exams_table.customContextMenuRequested.connect(self.show_context_menu)
        self.exams_table.cellDoubleClicked.connect(self.edit_exam)
        
        layout.addWidget(self.exams_table)
    
    def load_exams(self):
        """Load exams from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    e.ExamID, e.ExamName, e.ExamType, 
                    c.ClassName, 
                    CONVERT(varchar, e.ExamDate, 23) as ExamDate,
                    e.TotalMarks, e.PassingMarks, e.Status,
                    ay.YearName as AcademicYear
                FROM Exam e
                LEFT JOIN Class c ON e.ClassID = c.ClassID
                LEFT JOIN AcademicYear ay ON e.AcademicYear = ay.AcademicYearID
                ORDER BY e.ExamDate DESC
            """)
            exams = cursor.fetchall()
            cursor.close()
            
            self.exams_table.setRowCount(len(exams))
            
            for i, exam in enumerate(exams):
                for j in range(9):
                    value = exam[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Handle date
                    elif j == 4 and isinstance(value, (str)):
                        display_value = value
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.exams_table.setItem(i, j, item)
                    
                    # Color code status
                    if j == 7:  # Status column
                        status_value = exam[7] if len(exam) > 7 else ""
                        if status_value == 'Scheduled':
                            item.setBackground(QColor(254, 249, 195))  # Yellow
                            item.setForeground(QColor(133, 77, 14))
                        elif status_value == 'Conducted':
                            item.setBackground(QColor(220, 252, 231))  # Green
                            item.setForeground(QColor(21, 128, 61))
                        elif status_value == 'Cancelled':
                            item.setBackground(QColor(254, 226, 226))  # Red
                            item.setForeground(QColor(185, 28, 28))
                        elif status_value == 'Postponed':
                            item.setBackground(QColor(219, 234, 254))  # Blue
                            item.setForeground(QColor(29, 78, 216))
            
            # Emit refresh signal
            self.refresh_requested.emit()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load exams: {str(e)}")
            traceback.print_exc()
    
    def search_exams(self):
        """Search exams in table"""
        search_text = self.search_input.text().lower()
        for row in range(self.exams_table.rowCount()):
            match = False
            for col in range(self.exams_table.columnCount()):
                item = self.exams_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.exams_table.setRowHidden(row, not match)
    
    def filter_exams(self, filter_text):
        """Filter exams by status"""
        for row in range(self.exams_table.rowCount()):
            item = self.exams_table.item(row, 7)  # Status column
            if item:
                if filter_text == "All Exams" or item.text() == filter_text:
                    self.exams_table.setRowHidden(row, False)
                else:
                    self.exams_table.setRowHidden(row, True)
    
    def show_context_menu(self, position):
        """Show context menu for exam operations"""
        menu = QMenu()
        
        edit_action = QAction("Edit Exam", self)
        edit_action.triggered.connect(self.edit_exam)
        
        delete_action = QAction("Delete Exam", self)
        delete_action.triggered.connect(self.delete_exam)
        
        view_grades_action = QAction("View Grades", self)
        view_grades_action.triggered.connect(self.view_exam_grades)
        
        change_status_action = QAction("Change Status", self)
        change_status_action.triggered.connect(self.change_exam_status)
        
        menu.addAction(edit_action)
        menu.addAction(delete_action)
        menu.addAction(view_grades_action)
        menu.addAction(change_status_action)
        
        menu.exec_(self.exams_table.viewport().mapToGlobal(position))
    
    def add_exam(self):
        """Add new exam"""
        dialog = ExamDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_exams()
    
    def edit_exam(self):
        """Edit selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam to edit")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT * FROM Exam WHERE ExamID = ?", (exam_id,))
            exam = cursor.fetchone()
            cursor.close()
            
            if exam:
                dialog = ExamDialog(self.db_handler, exam, self)
                if dialog.exec_():
                    self.load_exams()
            else:
                QMessageBox.warning(self, "Warning", "Exam not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit exam: {str(e)}")
            traceback.print_exc()
    
    def delete_exam(self):
        """Delete selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam to delete")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        exam_name = self.exams_table.item(selected_row, 1).text()
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete exam:\n{exam_name} ({exam_id})?\n\n"
            "Note: This will also delete all grades associated with this exam.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Start transaction
                cursor.execute("BEGIN TRANSACTION")
                
                # Delete grades first (foreign key constraint)
                cursor.execute("DELETE FROM Grade WHERE ExamID = ?", (exam_id,))
                
                # Delete exam
                cursor.execute("DELETE FROM Exam WHERE ExamID = ?", (exam_id,))
                
                # Commit transaction
                cursor.execute("COMMIT")
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_exams()
                QMessageBox.information(self, "Success", f"Exam {exam_id} deleted successfully")
                
            except Exception as e:
                # Rollback on error
                try:
                    cursor.execute("ROLLBACK")
                except:
                    pass
                QMessageBox.critical(self, "Error", f"Failed to delete exam: {str(e)}")
                traceback.print_exc()
                try:
                    cursor.close()
                except:
                    pass
    
    def view_exam_grades(self):
        """View grades for selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam to view grades")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        exam_name = self.exams_table.item(selected_row, 1).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    g.StudentID, 
                    s.FirstName + ' ' + s.LastName as StudentName,
                    sub.SubjectName,
                    g.MarksObtained, g.TotalMarks,
                    g.Percentage, g.Grade,
                    CASE WHEN g.IsPassed = 1 THEN 'Pass' ELSE 'Fail' END as Result
                FROM Grade g
                JOIN Student s ON g.StudentID = s.StudentID
                JOIN Subject sub ON g.SubjectID = sub.SubjectID
                WHERE g.ExamID = ?
                ORDER BY s.RollNumber, sub.SubjectName
            """, (exam_id,))
            grades = cursor.fetchall()
            cursor.close()
            
            if grades:
                # Create dialog to display grades
                dialog = QDialog(self)
                dialog.setWindowTitle(f"Grades for {exam_name}")
                dialog.setGeometry(400, 200, 900, 500)
                
                layout = QVBoxLayout(dialog)
                
                # Summary
                summary_label = QLabel(f"Exam: {exam_name} | Total Grades: {len(grades)}")
                summary_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
                layout.addWidget(summary_label)
                
                # Grades table
                table = QTableWidget()
                table.setRowCount(len(grades))
                table.setColumnCount(8)
                table.setHorizontalHeaderLabels([
                    "Student ID", "Student Name", "Subject", 
                    "Marks Obtained", "Total Marks", "Percentage", 
                    "Grade", "Result"
                ])
                table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
                
                for i, grade in enumerate(grades):
                    for j in range(8):
                        value = grade[j]
                        display_value = str(value) if value is not None else ""
                        item = QTableWidgetItem(display_value)
                        table.setItem(i, j, item)
                        
                        # Color code result
                        if j == 7:  # Result column
                            if value == 'Pass':
                                item.setBackground(QColor(220, 252, 231))
                                item.setForeground(QColor(21, 128, 61))
                            else:
                                item.setBackground(QColor(254, 226, 226))
                                item.setForeground(QColor(185, 28, 28))
                
                layout.addWidget(table)
                
                # Close button
                close_btn = QPushButton("Close")
                close_btn.clicked.connect(dialog.accept)
                close_btn.setStyleSheet("""
                    QPushButton {
                        padding: 10px 20px;
                        background-color: #6b7280;
                        color: white;
                        border-radius: 4px;
                    }
                """)
                layout.addWidget(close_btn, alignment=Qt.AlignRight)
                
                dialog.exec_()
            else:
                QMessageBox.information(self, "No Grades", "No grades found for this exam.")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load grades: {str(e)}")
            traceback.print_exc()
    
    def change_exam_status(self):
        """Change status of selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        exam_name = self.exams_table.item(selected_row, 1).text()
        current_status = self.exams_table.item(selected_row, 7).text()
        
        statuses = ["Scheduled", "Conducted", "Cancelled", "Postponed"]
        
        new_status, ok = QInputDialog.getItem(
            self, "Change Exam Status",
            f"Change status for {exam_name}:\nCurrent status: {current_status}",
            statuses, statuses.index(current_status) if current_status in statuses else 0, False
        )
        
        if ok and new_status != current_status:
            try:
                cursor = self.db_handler.connection.cursor()
                cursor.execute(
                    "UPDATE Exam SET Status = ? WHERE ExamID = ?",
                    (new_status, exam_id)
                )
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_exams()
                QMessageBox.information(self, "Success", f"Exam status changed to {new_status}")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to change status: {str(e)}")
                traceback.print_exc()