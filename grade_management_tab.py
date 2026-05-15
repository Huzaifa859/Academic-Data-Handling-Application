# grade_management_tab.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox, QLineEdit, QComboBox,
                             QMenu, QAction, QDialog, QFormLayout, QSpinBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QColor
from grade_dialog import GradeDialog
import traceback

class GradeManagementTab(QWidget):
    """Tab for managing grades with full CRUD"""
    refresh_requested = pyqtSignal()
    
    def __init__(self, db_handler):
        super().__init__()
        self.db_handler = db_handler
        self.init_ui()
        self.load_grades()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_grade_btn = QPushButton("Add New Grade")
        self.add_grade_btn.clicked.connect(self.add_grade)
        self.add_grade_btn.setStyleSheet("""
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
        
        self.edit_grade_btn = QPushButton("Edit Grade")
        self.edit_grade_btn.clicked.connect(self.edit_grade)
        self.edit_grade_btn.setStyleSheet("""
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
        
        self.delete_grade_btn = QPushButton("Delete Grade")
        self.delete_grade_btn.clicked.connect(self.delete_grade)
        self.delete_grade_btn.setStyleSheet("""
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
        
        self.bulk_entry_btn = QPushButton("Bulk Entry")
        self.bulk_entry_btn.clicked.connect(self.bulk_grade_entry)
        self.bulk_entry_btn.setStyleSheet("""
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
        refresh_btn.clicked.connect(self.load_grades)
        
        # Search
        search_label = QLabel("Search:")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by student, exam, or subject...")
        self.search_input.textChanged.connect(self.search_grades)
        
        # Filter
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All Grades", "Pass", "Fail"])
        self.filter_combo.currentTextChanged.connect(self.filter_grades)
        
        # Class filter
        self.class_filter_combo = QComboBox()
        self.class_filter_combo.addItem("All Classes")
        self.load_classes_for_filter()
        self.class_filter_combo.currentTextChanged.connect(self.filter_by_class)
        
        toolbar.addWidget(self.add_grade_btn)
        toolbar.addWidget(self.edit_grade_btn)
        toolbar.addWidget(self.delete_grade_btn)
        toolbar.addWidget(self.bulk_entry_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_input)
        toolbar.addWidget(QLabel("Result:"))
        toolbar.addWidget(self.filter_combo)
        toolbar.addWidget(QLabel("Class:"))
        toolbar.addWidget(self.class_filter_combo)
        
        layout.addLayout(toolbar)
        
        # Grades table
        self.grades_table = QTableWidget()
        self.grades_table.setColumnCount(10)
        self.grades_table.setHorizontalHeaderLabels([
            "Student ID", "Student Name", "Exam", "Subject", 
            "Marks Obtained", "Total Marks", "Percentage", 
            "Grade", "Result", "Entered By"
        ])
        self.grades_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.grades_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.grades_table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.grades_table.customContextMenuRequested.connect(self.show_context_menu)
        self.grades_table.cellDoubleClicked.connect(self.edit_grade)
        
        layout.addWidget(self.grades_table)
    
    def load_classes_for_filter(self):
        """Load classes for filter dropdown"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT DISTINCT ClassName FROM Class ORDER BY ClassName")
            classes = cursor.fetchall()
            cursor.close()
            
            for class_item in classes:
                self.class_filter_combo.addItem(class_item[0])
                
        except Exception as e:
            print(f"Error loading classes for filter: {e}")
    
    def load_grades(self):
        """Load grades from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    g.StudentID, 
                    s.FirstName + ' ' + s.LastName as StudentName,
                    e.ExamName,
                    sub.SubjectName,
                    g.MarksObtained, g.TotalMarks,
                    g.Percentage, g.Grade,
                    CASE WHEN g.IsPassed = 1 THEN 'Pass' ELSE 'Fail' END as Result,
                    g.EnteredBy,
                    c.ClassName
                FROM Grade g
                JOIN Student s ON g.StudentID = s.StudentID
                JOIN Exam e ON g.ExamID = e.ExamID
                JOIN Subject sub ON g.SubjectID = sub.SubjectID
                JOIN Class c ON g.ClassID = c.ClassID
                ORDER BY e.ExamDate DESC, s.StudentID
            """)
            grades = cursor.fetchall()
            cursor.close()
            
            self.grades_table.setRowCount(len(grades))
            
            for i, grade in enumerate(grades):
                for j in range(10):  # Only show first 10 columns, hide class name
                    value = grade[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Format percentage
                    elif j == 6 and value is not None:
                        try:
                            display_value = f"{float(value):.1f}%"
                        except:
                            display_value = str(value)
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.grades_table.setItem(i, j, item)
                    
                    # Store class name in hidden column for filtering
                    if j == 9:
                        self.grades_table.setItem(i, 10, QTableWidgetItem(str(grade[10]) if grade[10] else ""))
                    
                    # Color code result
                    if j == 8:  # Result column
                        if value == 'Pass':
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                        else:
                            item.setBackground(QColor(254, 226, 226))
                            item.setForeground(QColor(185, 28, 28))
            
            # Emit refresh signal
            self.refresh_requested.emit()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load grades: {str(e)}")
            traceback.print_exc()
    
    def search_grades(self):
        """Search grades in table"""
        search_text = self.search_input.text().lower()
        for row in range(self.grades_table.rowCount()):
            match = False
            for col in range(10):  # Search only visible columns
                item = self.grades_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.grades_table.setRowHidden(row, not match)
    
    def filter_grades(self, filter_text):
        """Filter grades by result"""
        for row in range(self.grades_table.rowCount()):
            item = self.grades_table.item(row, 8)  # Result column
            if item:
                if filter_text == "All Grades" or item.text() == filter_text:
                    self.grades_table.setRowHidden(row, False)
                else:
                    self.grades_table.setRowHidden(row, True)
    
    def filter_by_class(self, class_name):
        """Filter grades by class"""
        if class_name == "All Classes":
            for row in range(self.grades_table.rowCount()):
                self.grades_table.setRowHidden(row, False)
        else:
            for row in range(self.grades_table.rowCount()):
                class_item = self.grades_table.item(row, 10)  # Hidden class column
                if class_item and class_item.text() == class_name:
                    self.grades_table.setRowHidden(row, False)
                else:
                    self.grades_table.setRowHidden(row, True)
    
    def show_context_menu(self, position):
        """Show context menu for grade operations"""
        menu = QMenu()
        
        edit_action = QAction("Edit Grade", self)
        edit_action.triggered.connect(self.edit_grade)
        
        delete_action = QAction("Delete Grade", self)
        delete_action.triggered.connect(self.delete_grade)
        
        recalculate_action = QAction("Recalculate Grade", self)
        recalculate_action.triggered.connect(self.recalculate_grade)
        
        menu.addAction(edit_action)
        menu.addAction(delete_action)
        menu.addAction(recalculate_action)
        
        menu.exec_(self.grades_table.viewport().mapToGlobal(position))
    
    def add_grade(self):
        """Add new grade"""
        dialog = GradeDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_grades()
    
    def edit_grade(self):
        """Edit selected grade"""
        selected_row = self.grades_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a grade to edit")
            return
        
        student_id = self.grades_table.item(selected_row, 0).text()
        exam_name = self.grades_table.item(selected_row, 2).text()
        subject_name = self.grades_table.item(selected_row, 3).text()
        
        try:
            # Find the grade ID
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT g.* 
                FROM Grade g
                JOIN Exam e ON g.ExamID = e.ExamID
                JOIN Subject s ON g.SubjectID = s.SubjectID
                WHERE g.StudentID = ? AND e.ExamName = ? AND s.SubjectName = ?
            """, (student_id, exam_name, subject_name))
            
            grade = cursor.fetchone()
            cursor.close()
            
            if grade:
                dialog = GradeDialog(self.db_handler, grade, self)
                if dialog.exec_():
                    self.load_grades()
            else:
                QMessageBox.warning(self, "Warning", "Grade not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit grade: {str(e)}")
            traceback.print_exc()
    
    def delete_grade(self):
        """Delete selected grade"""
        selected_row = self.grades_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a grade to delete")
            return
        
        student_id = self.grades_table.item(selected_row, 0).text()
        student_name = self.grades_table.item(selected_row, 1).text()
        exam_name = self.grades_table.item(selected_row, 2).text()
        subject_name = self.grades_table.item(selected_row, 3).text()
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete grade for:\n"
            f"Student: {student_name}\n"
            f"Exam: {exam_name}\n"
            f"Subject: {subject_name}",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Find and delete the grade
                cursor.execute("""
                    DELETE g
                    FROM Grade g
                    JOIN Exam e ON g.ExamID = e.ExamID
                    JOIN Subject s ON g.SubjectID = s.SubjectID
                    WHERE g.StudentID = ? AND e.ExamName = ? AND s.SubjectName = ?
                """, (student_id, exam_name, subject_name))
                
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_grades()
                QMessageBox.information(self, "Success", "Grade deleted successfully")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete grade: {str(e)}")
                traceback.print_exc()
    
    def bulk_grade_entry(self):
        """Open bulk grade entry dialog"""
        dialog = GradeDialog(self.db_handler, None, self)
        # Set to bulk entry tab
        if hasattr(dialog, 'tab_widget'):
            dialog.tab_widget.setCurrentIndex(1)
        
        if dialog.exec_():
            self.load_grades()
    
    def recalculate_grade(self):
        """Recalculate selected grade based on marks"""
        selected_row = self.grades_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a grade to recalculate")
            return
        
        student_id = self.grades_table.item(selected_row, 0).text()
        exam_name = self.grades_table.item(selected_row, 2).text()
        subject_name = self.grades_table.item(selected_row, 3).text()
        current_marks = self.grades_table.item(selected_row, 4).text()
        total_marks = self.grades_table.item(selected_row, 5).text()
        
        # Dialog to enter new marks
        dialog = QDialog(self)
        dialog.setWindowTitle("Recalculate Grade")
        dialog.setGeometry(400, 200, 300, 200)
        
        layout = QFormLayout(dialog)
        
        marks_obtained = QSpinBox()
        marks_obtained.setRange(0, 500)
        marks_obtained.setValue(int(current_marks) if current_marks.isdigit() else 0)
        
        total_marks_input = QSpinBox()
        total_marks_input.setRange(0, 500)
        total_marks_input.setValue(int(total_marks) if total_marks.isdigit() else 100)
        
        layout.addRow("Marks Obtained:", marks_obtained)
        layout.addRow("Total Marks:", total_marks_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        calculate_btn = QPushButton("Recalculate")
        calculate_btn.clicked.connect(lambda: self.do_recalculate(
            dialog, student_id, exam_name, subject_name, 
            marks_obtained.value(), total_marks_input.value()
        ))
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(dialog.reject)
        
        button_layout.addWidget(calculate_btn)
        button_layout.addWidget(cancel_btn)
        layout.addRow(button_layout)
        
        dialog.exec_()
    
    def do_recalculate(self, dialog, student_id, exam_name, subject_name, marks_obtained, total_marks):
        """Perform grade recalculation"""
        try:
            percentage = (marks_obtained / total_marks * 100) if total_marks > 0 else 0
            
            # Determine grade
            if percentage >= 90:
                grade = "A+"
                grade_points = 4.0
                is_passed = 1
            elif percentage >= 80:
                grade = "A"
                grade_points = 3.7
                is_passed = 1
            elif percentage >= 70:
                grade = "B"
                grade_points = 3.3
                is_passed = 1
            elif percentage >= 60:
                grade = "C"
                grade_points = 3.0
                is_passed = 1
            elif percentage >= 50:
                grade = "D"
                grade_points = 2.7
                is_passed = 1
            elif percentage >= 40:
                grade = "E"
                grade_points = 2.3
                is_passed = 1
            else:
                grade = "F"
                grade_points = 0.0
                is_passed = 0
            
            cursor = self.db_handler.connection.cursor()
            
            cursor.execute("""
                UPDATE g
                SET g.MarksObtained = ?, g.TotalMarks = ?,
                    g.Grade = ?, g.GradePoints = ?, g.IsPassed = ?,
                    g.EnteredDate = GETDATE()
                FROM Grade g
                JOIN Exam e ON g.ExamID = e.ExamID
                JOIN Subject s ON g.SubjectID = s.SubjectID
                WHERE g.StudentID = ? AND e.ExamName = ? AND s.SubjectName = ?
            """, (marks_obtained, total_marks, grade, grade_points, is_passed,
                  student_id, exam_name, subject_name))
            
            self.db_handler.connection.commit()
            cursor.close()
            
            dialog.accept()
            self.load_grades()
            QMessageBox.information(self, "Success", "Grade recalculated successfully")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to recalculate grade: {str(e)}")
            traceback.print_exc()