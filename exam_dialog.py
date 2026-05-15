# exam_dialog.py
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QDateEdit, QTextEdit,
                             QPushButton, QMessageBox, QFormLayout, 
                             QGroupBox, QTabWidget, QWidget, QSpinBox,
                             QDoubleSpinBox, QCheckBox, QGridLayout,
                             QTimeEdit, QTableWidget, QTableWidgetItem,
                             QHeaderView, QAbstractItemView)
from PyQt5.QtCore import Qt, QDate, QTime
from PyQt5.QtGui import QFont
from datetime import datetime

class ExamDialog(QDialog):
    """Dialog for adding/editing exams"""
    def __init__(self, db_handler, exam_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.exam_data = exam_data
        self.is_edit_mode = exam_data is not None
        self.init_ui()
        self.load_classes()
    
    def init_ui(self):
        title = "Edit Exam" if self.is_edit_mode else "Add New Exam"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 600, 500)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Create form
        form_group = QGroupBox("Exam Information")
        form_layout = QFormLayout(form_group)
        form_layout.setSpacing(10)
        
        # Exam ID
        self.exam_id = QLineEdit()
        self.exam_id.setPlaceholderText("Auto-generated if new")
        form_layout.addRow("Exam ID:", self.exam_id)
        
        # Exam Name
        self.exam_name = QLineEdit()
        self.exam_name.setPlaceholderText("e.g., Mid-Term Exam 2024")
        form_layout.addRow("Exam Name:", self.exam_name)
        
        # Exam Type
        self.exam_type = QComboBox()
        self.exam_type.addItems(["Regular", "Mid-Term", "Final", "Quiz", "Test", "Practical"])
        form_layout.addRow("Exam Type:", self.exam_type)
        
        # Class
        self.class_combo = QComboBox()
        form_layout.addRow("Class:", self.class_combo)
        
        # Date
        self.exam_date = QDateEdit()
        self.exam_date.setDate(QDate.currentDate().addDays(7))
        self.exam_date.setCalendarPopup(True)
        form_layout.addRow("Exam Date:", self.exam_date)
        
        # Time
        time_group = QHBoxLayout()
        self.start_time = QTimeEdit()
        self.start_time.setTime(QTime(9, 0))
        self.end_time = QTimeEdit()
        self.end_time.setTime(QTime(12, 0))
        
        time_group.addWidget(QLabel("Start:"))
        time_group.addWidget(self.start_time)
        time_group.addWidget(QLabel("End:"))
        time_group.addWidget(self.end_time)
        form_layout.addRow("Time:", time_group)
        
        # Marks
        marks_group = QHBoxLayout()
        self.total_marks = QSpinBox()
        self.total_marks.setRange(0, 500)
        self.total_marks.setValue(100)
        self.passing_marks = QSpinBox()
        self.passing_marks.setRange(0, 500)
        self.passing_marks.setValue(33)
        
        marks_group.addWidget(QLabel("Total:"))
        marks_group.addWidget(self.total_marks)
        marks_group.addWidget(QLabel("Passing:"))
        marks_group.addWidget(self.passing_marks)
        form_layout.addRow("Marks:", marks_group)
        
        # Academic Year
        self.academic_year = QComboBox()
        self.load_academic_years()
        form_layout.addRow("Academic Year:", self.academic_year)
        
        # Status
        self.status = QComboBox()
        self.status.addItems(["Scheduled", "Conducted", "Cancelled", "Postponed"])
        form_layout.addRow("Status:", self.status)
        
        # Remarks
        self.remarks = QTextEdit()
        self.remarks.setMaximumHeight(60)
        self.remarks.setPlaceholderText("Any remarks about the exam...")
        form_layout.addRow("Remarks:", self.remarks)
        
        layout.addWidget(form_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_exam)
        self.save_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #10b981;
                color: white;
                font-weight: bold;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
        """)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #6b7280;
                color: white;
                font-weight: bold;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        button_layout.addStretch()
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
        # Load data if editing
        if self.is_edit_mode:
            self.load_existing_data()
    
    def load_classes(self):
        """Load classes from database"""
        try:
            self.db_handler.cursor.execute("SELECT ClassID, ClassName FROM Class ORDER BY ClassName")
            classes = self.db_handler.cursor.fetchall()
            
            self.class_combo.clear()
            self.class_combo.addItem("-- Select Class --", None)
            for class_item in classes:
                self.class_combo.addItem(f"{class_item[1]} ({class_item[0]})", class_item[0])
                
        except Exception as e:
            print(f"Error loading classes: {e}")
    
    def load_academic_years(self):
        """Load academic years from database"""
        try:
            self.db_handler.cursor.execute("SELECT AcademicYearID, YearName FROM AcademicYear ORDER BY StartDate DESC")
            years = self.db_handler.cursor.fetchall()
            
            self.academic_year.clear()
            self.academic_year.addItem("-- Select Academic Year --", None)
            for year in years:
                self.academic_year.addItem(f"{year[1]} ({year[0]})", year[0])
                
        except Exception as e:
            print(f"Error loading academic years: {e}")
    
    def load_existing_data(self):
        """Load existing exam data"""
        if not self.exam_data:
            return
        
        try:
            # Basic info
            self.exam_id.setText(self.exam_data[0])
            self.exam_name.setText(self.exam_data[1])
            self.exam_type.setCurrentText(self.exam_data[2] if self.exam_data[2] else "Regular")
            
            # Class
            class_id = self.exam_data[3]
            if class_id:
                for i in range(self.class_combo.count()):
                    if self.class_combo.itemData(i) == class_id:
                        self.class_combo.setCurrentIndex(i)
                        break
            
            # Date
            if self.exam_data[4]:
                self.exam_date.setDate(QDate.fromString(str(self.exam_data[4]), "yyyy-MM-dd"))
            
            # Time
            if self.exam_data[5]:  # Start time
                try:
                    time_parts = str(self.exam_data[5]).split(':')
                    if len(time_parts) >= 2:
                        self.start_time.setTime(QTime(int(time_parts[0]), int(time_parts[1])))
                except:
                    pass
            
            if self.exam_data[6]:  # End time
                try:
                    time_parts = str(self.exam_data[6]).split(':')
                    if len(time_parts) >= 2:
                        self.end_time.setTime(QTime(int(time_parts[0]), int(time_parts[1])))
                except:
                    pass
            
            # Marks
            self.total_marks.setValue(self.exam_data[7] if self.exam_data[7] else 100)
            self.passing_marks.setValue(self.exam_data[8] if self.exam_data[8] else 33)
            
            # Academic Year
            academic_year_id = self.exam_data[9]
            if academic_year_id:
                for i in range(self.academic_year.count()):
                    if self.academic_year.itemData(i) == academic_year_id:
                        self.academic_year.setCurrentIndex(i)
                        break
            
            # Status
            self.status.setCurrentText(self.exam_data[10] if self.exam_data[10] else "Scheduled")
            
            # Remarks
            self.remarks.setText(self.exam_data[11] if self.exam_data[11] else "")
            
        except Exception as e:
            print(f"Error loading exam data: {e}")
    
    def save_exam(self):
        """Save exam data"""
        # Validate required fields
        if not self.exam_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter exam name!")
            return
        
        class_id = self.class_combo.currentData()
        if not class_id:
            QMessageBox.warning(self, "Validation Error", "Please select a class!")
            return
        
        academic_year_id = self.academic_year.currentData()
        if not academic_year_id:
            QMessageBox.warning(self, "Validation Error", "Please select academic year!")
            return
        
        # Validate time
        if self.start_time.time() >= self.end_time.time():
            QMessageBox.warning(self, "Validation Error", "End time must be after start time!")
            return
        
        # Validate marks
        if self.passing_marks.value() > self.total_marks.value():
            QMessageBox.warning(self, "Validation Error", "Passing marks cannot exceed total marks!")
            return
        
        try:
            # Generate or get exam ID
            exam_id = self.exam_id.text()
            if not exam_id and not self.is_edit_mode:
                # Generate new ID
                year = datetime.now().year % 100
                self.db_handler.cursor.execute("SELECT MAX(ExamID) FROM Exam")
                max_id = self.db_handler.cursor.fetchone()[0]
                if max_id and max_id.startswith("E"):
                    num = int(max_id[1:]) + 1
                else:
                    num = 1
                exam_id = f"E{num:03d}"
            
            # Save exam data
            if self.is_edit_mode:
                self.update_exam(exam_id)
            else:
                self.add_new_exam(exam_id)
            
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save exam: {str(e)}")
    
    def update_exam(self, exam_id):
        """Update existing exam"""
        query = """
            UPDATE Exam SET
                ExamName = ?, ExamType = ?, ClassID = ?, ExamDate = ?,
                StartTime = ?, EndTime = ?, TotalMarks = ?, PassingMarks = ?,
                AcademicYear = ?, Status = ?, Remarks = ?
            WHERE ExamID = ?
        """
        
        params = (
            self.exam_name.text(),
            self.exam_type.currentText(),
            self.class_combo.currentData(),
            self.exam_date.date().toString("yyyy-MM-dd"),
            self.start_time.time().toString("HH:mm"),
            self.end_time.time().toString("HH:mm"),
            self.total_marks.value(),
            self.passing_marks.value(),
            self.academic_year.currentData(),
            self.status.currentText(),
            self.remarks.toPlainText(),
            exam_id
        )
        
        self.db_handler.cursor.execute(query, params)
        self.db_handler.connection.commit()
        
        QMessageBox.information(self, "Success", "Exam updated successfully!")
    
    def add_new_exam(self, exam_id):
        """Add new exam"""
        query = """
            INSERT INTO Exam (
                ExamID, ExamName, ExamType, ClassID, ExamDate,
                StartTime, EndTime, TotalMarks, PassingMarks,
                AcademicYear, Status, Remarks
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        params = (
            exam_id,
            self.exam_name.text(),
            self.exam_type.currentText(),
            self.class_combo.currentData(),
            self.exam_date.date().toString("yyyy-MM-dd"),
            self.start_time.time().toString("HH:mm"),
            self.end_time.time().toString("HH:mm"),
            self.total_marks.value(),
            self.passing_marks.value(),
            self.academic_year.currentData(),
            self.status.currentText(),
            self.remarks.toPlainText()
        )
        
        self.db_handler.cursor.execute(query, params)
        self.db_handler.connection.commit()
        
        QMessageBox.information(self, "Success", f"Exam {exam_id} added successfully!")