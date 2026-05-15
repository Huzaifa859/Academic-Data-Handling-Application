# transaction_dialogs.py (updated with professional look)
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QDateEdit, QTextEdit,
                             QPushButton, QMessageBox, QFormLayout, 
                             QGroupBox, QTabWidget, QWidget, QTableWidget,
                             QTableWidgetItem, QHeaderView, QSpinBox,
                             QDoubleSpinBox, QCheckBox, QGridLayout,
                             QProgressDialog, QApplication)
from PyQt5.QtCore import Qt, QDate, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QColor
import json
from datetime import datetime

class TransactionWorker(QThread):
    """Worker thread for database transactions"""
    finished = pyqtSignal(bool, str, dict)
    progress = pyqtSignal(int, str)
    
    def __init__(self, db_handler, operation, data):
        super().__init__()
        self.db_handler = db_handler
        self.operation = operation
        self.data = data
    
    def run(self):
        try:
            self.progress.emit(10, "Starting transaction...")
            
            if self.operation == 'add_student':
                success, message = self.db_handler.add_student_transactional(self.data)
                result_data = {}
                
            elif self.operation == 'process_fee':
                success, message, receipt = self.db_handler.process_fee_payment(self.data)
                result_data = {'receipt': receipt}
                
            elif self.operation == 'record_attendance':
                # Make sure we're passing the dictionary, not a modified version
                success, message = self.db_handler.record_attendance_bulk(self.data)
                result_data = {}
                
            else:
                success = False
                message = f"Unknown operation: {self.operation}"
                result_data = {}
            
            self.progress.emit(100, "Transaction completed")
            self.finished.emit(success, message, result_data)
            
        except Exception as e:
            self.finished.emit(False, f"Transaction error: {str(e)}", {})
        
class AddStudentTransactionDialog(QDialog):
    """Dialog for adding student with transaction feedback"""
    def __init__(self, db_handler, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.init_ui()
        self.load_class_data()
    
    def init_ui(self):
        self.setWindowTitle("Add New Student")
        self.setGeometry(200, 200, 700, 550)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Create form
        form_group = QGroupBox("Student Information")
        form_layout = QFormLayout(form_group)
        form_layout.setSpacing(10)
        
        # Student ID
        self.student_id = QLineEdit()
        self.student_id.setPlaceholderText("Auto-generated")
        form_layout.addRow("Student ID:", self.student_id)
        
        # Name
        name_layout = QHBoxLayout()
        self.first_name = QLineEdit()
        self.first_name.setPlaceholderText("First Name")
        self.last_name = QLineEdit()
        self.last_name.setPlaceholderText("Last Name")
        name_layout.addWidget(self.first_name)
        name_layout.addWidget(self.last_name)
        form_layout.addRow("Name:", name_layout)
        
        # Date of Birth
        self.dob = QDateEdit()
        self.dob.setDate(QDate.currentDate().addYears(-10))
        self.dob.setCalendarPopup(True)
        form_layout.addRow("Date of Birth:", self.dob)
        
        # Gender
        self.gender = QComboBox()
        self.gender.addItems(["Male", "Female"])
        form_layout.addRow("Gender:", self.gender)
        
        # Class and Section
        self.class_combo = QComboBox()
        form_layout.addRow("Class:", self.class_combo)
        
        self.section_combo = QComboBox()
        form_layout.addRow("Section:", self.section_combo)
        
        # Connect class selection to load sections
        self.class_combo.currentIndexChanged.connect(self.on_class_selected)
        
        # Roll Number
        self.roll_number = QSpinBox()
        self.roll_number.setRange(1, 100)
        form_layout.addRow("Roll Number:", self.roll_number)
        
        # Guardian Info
        guardian_group = QGroupBox("Guardian Information")
        guardian_layout = QFormLayout(guardian_group)
        
        self.guardian_name = QLineEdit()
        self.guardian_name.setPlaceholderText("Guardian's Full Name")
        guardian_layout.addRow("Guardian Name:", self.guardian_name)
        
        self.relationship = QComboBox()
        self.relationship.addItems(["Father", "Mother", "Brother", "Sister", "Uncle", "Aunt"])
        guardian_layout.addRow("Relationship:", self.relationship)
        
        self.guardian_phone = QLineEdit()
        self.guardian_phone.setPlaceholderText("0300-1234567")
        guardian_layout.addRow("Phone:", self.guardian_phone)
        
        form_layout.addRow(guardian_group)
        
        layout.addWidget(form_group)
        
        # Status
        self.status_label = QLabel("Ready to add student...")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #f3f4f6;
                border: 1px solid #d1d5db;
                border-radius: 4px;
                color: #4b5563;
            }
        """)
        layout.addWidget(self.status_label)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.add_btn = QPushButton("Add Student")
        self.add_btn.clicked.connect(self.add_student)
        self.add_btn.setStyleSheet("""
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
        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
    
    def load_class_data(self):
        """Load classes from database into dropdown"""
        try:
            self.class_combo.clear()
            self.class_combo.addItem("-- Select Class --", None)
            
            # Fetch classes with available seats
            query = """
                SELECT ClassID, ClassName 
                FROM Class 
                WHERE CurrentEnrollment < TotalSeats 
                ORDER BY Level, ClassName
            """
            
            self.db_handler.cursor.execute(query)
            classes = self.db_handler.cursor.fetchall()
            
            if not classes:
                self.status_label.setText("No classes have available seats")
                self.status_label.setStyleSheet("""
                    QLabel {
                        padding: 10px;
                        background-color: #fee2e2;
                        border: 1px solid #fecaca;
                        border-radius: 4px;
                        color: #991b1b;
                    }
                """)
                return
            
            for class_item in classes:
                class_id, class_name = class_item
                display_text = f"{class_name} ({class_id})"
                self.class_combo.addItem(display_text, class_id)
            
            self.status_label.setText(f"Loaded {len(classes)} classes")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #d1fae5;
                    border: 1px solid #a7f3d0;
                    border-radius: 4px;
                    color: #065f46;
                }
            """)
            
        except Exception as e:
            self.status_label.setText(f"Error loading classes: {str(e)}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #fee2e2;
                    border: 1px solid #fecaca;
                    border-radius: 4px;
                    color: #991b1b;
                }
            """)
    
    def on_class_selected(self, index):
        """When a class is selected, load its sections"""
        try:
            self.section_combo.clear()
            self.section_combo.addItem("-- Select Section --", None)
            
            # Get selected class ID
            class_id = self.class_combo.currentData()
            if not class_id:
                return
            
            # Fetch sections for this class with available seats
            query = """
                SELECT SectionID, SectionName 
                FROM Section 
                WHERE ClassID = ? AND CurrentStudents < MaxStudents 
                ORDER BY SectionName
            """
            
            self.db_handler.cursor.execute(query, (class_id,))
            sections = self.db_handler.cursor.fetchall()
            
            if not sections:
                self.status_label.setText(f"No sections available for selected class")
                self.status_label.setStyleSheet("""
                    QLabel {
                        padding: 10px;
                        background-color: #fef3c7;
                        border: 1px solid #fde68a;
                        border-radius: 4px;
                        color: #92400e;
                    }
                """)
                return
            
            for section in sections:
                section_id, section_name = section
                display_text = f"{section_name} ({section_id})"
                self.section_combo.addItem(display_text, section_id)
            
            self.status_label.setText(f"Loaded {len(sections)} sections")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #d1fae5;
                    border: 1px solid #a7f3d0;
                    border-radius: 4px;
                    color: #065f46;
                }
            """)
            
        except Exception as e:
            self.status_label.setText(f"Error loading sections: {str(e)}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #fee2e2;
                    border: 1px solid #fecaca;
                    border-radius: 4px;
                    color: #991b1b;
                }
            """)
    
    def add_student(self):
        # Validate inputs
        if not self.first_name.text() or not self.last_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter student name!")
            return
        
        if not self.guardian_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter guardian name!")
            return
        
        class_id = self.class_combo.currentData()
        section_id = self.section_combo.currentData()
        
        if not class_id:
            QMessageBox.warning(self, "Validation Error", "Please select a class!")
            return
        
        if not section_id:
            QMessageBox.warning(self, "Validation Error", "Please select a section!")
            return
        
        # Prepare data
        student_id = self.student_id.text()
        if not student_id:
            # Auto-generate ID
            year = datetime.now().year % 100
            student_id = f"S{year}001"
        
        student_data = {
            'student_id': student_id,
            'first_name': self.first_name.text(),
            'last_name': self.last_name.text(),
            'dob': self.dob.date().toString("yyyy-MM-dd"),
            'gender': self.gender.currentText(),
            'address': 'Address not provided',
            'city': 'Islamabad',
            'province': 'ICT',
            'phone': '000-0000000',
            'email': '',
            'admission_date': datetime.now().strftime("%Y-%m-%d"),
            'class_id': class_id,
            'section_id': section_id,
            'roll_number': self.roll_number.value(),
            'guardian_name': self.guardian_name.text(),
            'relationship': self.relationship.currentText(),
            'guardian_phone': self.guardian_phone.text(),
            'guardian_cnic': ''
        }
        
        # Show progress dialog
        self.progress_dialog = QProgressDialog("Adding student...", "Cancel", 0, 100, self)
        self.progress_dialog.setWindowTitle("Transaction in Progress")
        self.progress_dialog.setWindowModality(Qt.WindowModal)
        
        # Create worker thread
        self.worker = TransactionWorker(self.db_handler, 'add_student', student_data)
        self.worker.progress.connect(self.update_progress)
        self.worker.finished.connect(self.transaction_complete)
        
        # Start transaction
        self.status_label.setText("Starting transaction...")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #fef3c7;
                border: 1px solid #fde68a;
                border-radius: 4px;
                color: #92400e;
            }
        """)
        self.add_btn.setEnabled(False)
        
        self.worker.start()
        self.progress_dialog.show()
    
    def update_progress(self, value, message):
        self.progress_dialog.setValue(value)
        self.progress_dialog.setLabelText(message)
    
    def transaction_complete(self, success, message, data):
        self.progress_dialog.close()
        self.add_btn.setEnabled(True)
        
        if success:
            self.status_label.setText(f"Success: {message}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #d1fae5;
                    border: 1px solid #a7f3d0;
                    border-radius: 4px;
                    color: #065f46;
                }
            """)
            QMessageBox.information(self, "Success", message)
            self.accept()
        else:
            self.status_label.setText(f"Error: {message}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #fee2e2;
                    border: 1px solid #fecaca;
                    border-radius: 4px;
                    color: #991b1b;
                }
            """)
            QMessageBox.critical(self, "Transaction Failed", message)

class FeePaymentDialog(QDialog):
    """Dialog for processing fee payments with transactions"""
    def __init__(self, db_handler, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Process Fee Payment")
        self.setGeometry(300, 200, 500, 450)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Student selection
        student_group = QGroupBox("Student Selection")
        student_layout = QFormLayout(student_group)
        
        self.student_combo = QComboBox()
        self.load_students()
        student_layout.addRow("Student:", self.student_combo)
        
        self.student_info = QLabel("Select a student...")
        self.student_info.setStyleSheet("color: #6b7280; font-style: italic;")
        student_layout.addRow("Student Information:", self.student_info)
        
        layout.addWidget(student_group)
        
        # Payment details
        payment_group = QGroupBox("Payment Details")
        payment_layout = QFormLayout(payment_group)
        
        self.fee_type = QComboBox()
        self.fee_type.addItems(["Tuition Fee", "Admission Fee", "Exam Fee", "Lab Fee", "Sports Fee"])
        payment_layout.addRow("Fee Type:", self.fee_type)
        
        self.amount = QDoubleSpinBox()
        self.amount.setRange(0, 100000)
        self.amount.setValue(4000.00)
        self.amount.setPrefix("PKR ")
        self.amount.setDecimals(2)
        payment_layout.addRow("Amount:", self.amount)
        
        self.paid_amount = QDoubleSpinBox()
        self.paid_amount.setRange(0, 100000)
        self.paid_amount.setValue(4000.00)
        self.paid_amount.setPrefix("PKR ")
        self.paid_amount.setDecimals(2)
        self.paid_amount.valueChanged.connect(self.update_balance)
        payment_layout.addRow("Paid Amount:", self.paid_amount)
        
        self.balance_label = QLabel("Balance: PKR 0.00")
        payment_layout.addRow("Balance:", self.balance_label)
        
        self.payment_mode = QComboBox()
        self.payment_mode.addItems(["Cash", "Bank Transfer", "Cheque", "Online", "Card"])
        payment_layout.addRow("Payment Mode:", self.payment_mode)
        
        layout.addWidget(payment_group)
        
        # Status
        self.status_label = QLabel("Ready to process payment...")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #f3f4f6;
                border: 1px solid #d1d5db;
                border-radius: 4px;
                color: #4b5563;
            }
        """)
        layout.addWidget(self.status_label)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.pay_btn = QPushButton("Process Payment")
        self.pay_btn.clicked.connect(self.process_payment)
        self.pay_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #3b82f6;
                color: white;
                font-weight: bold;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2563eb;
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
        button_layout.addWidget(self.pay_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
        # Connect student selection
        self.student_combo.currentIndexChanged.connect(self.update_student_info)
    
    def load_students(self):
        students = self.db_handler.get_students()
        for student in students:
            self.student_combo.addItem(
                f"{student['StudentID']} - {student['FullName']}", 
                student['StudentID']
            )
    
    def update_student_info(self):
        """Update student information when selected"""
        student_id = self.student_combo.currentData()
        if not student_id:
            self.student_info.setText("Select a student...")
            return
        
        try:
            self.db_handler.cursor.execute("""
                SELECT s.FullName, c.ClassName, sec.SectionName
                FROM Student s
                LEFT JOIN Class c ON s.ClassID = c.ClassID
                LEFT JOIN Section sec ON s.SectionID = sec.SectionID
                WHERE s.StudentID = ?
            """, student_id)
            
            student = self.db_handler.cursor.fetchone()
            if student:
                self.student_info.setText(f"{student[0]} | {student[1]} | {student[2]}")
            else:
                self.student_info.setText("Student not found")
                
        except Exception as e:
            self.student_info.setText("Error loading student info")
    
    def update_balance(self):
        balance = self.amount.value() - self.paid_amount.value()
        self.balance_label.setText(f"Balance: PKR {balance:,.2f}")
        
        if balance < 0:
            self.balance_label.setStyleSheet("color: #dc2626; font-weight: bold;")
        elif balance > 0:
            self.balance_label.setStyleSheet("color: #d97706; font-weight: bold;")
        else:
            self.balance_label.setStyleSheet("color: #059669; font-weight: bold;")
    
    def process_payment(self):
        student_id = self.student_combo.currentData()
        if not student_id:
            QMessageBox.warning(self, "Error", "Please select a student!")
            return
        
        if self.paid_amount.value() <= 0:
            QMessageBox.warning(self, "Error", "Paid amount must be greater than 0!")
            return
        
        # Prepare payment data
        payment_data = {
            'student_id': student_id,
            'fee_type': self.fee_type.currentText(),
            'amount': float(self.amount.value()),
            'paid_amount': float(self.paid_amount.value()),
            'payment_mode': self.payment_mode.currentText(),
            'collected_by': 'Admin'
        }
        
        # Show progress dialog
        self.progress_dialog = QProgressDialog("Processing payment...", "Cancel", 0, 100, self)
        self.progress_dialog.setWindowTitle("Payment Transaction")
        
        # Create worker thread
        self.worker = TransactionWorker(self.db_handler, 'process_fee', payment_data)
        self.worker.progress.connect(self.update_progress)
        self.worker.finished.connect(self.payment_complete)
        
        # Start transaction
        self.status_label.setText("Processing payment transaction...")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #fef3c7;
                border: 1px solid #fde68a;
                border-radius: 4px;
                color: #92400e;
            }
        """)
        self.pay_btn.setEnabled(False)
        
        self.worker.start()
        self.progress_dialog.show()
    
    def update_progress(self, value, message):
        self.progress_dialog.setValue(value)
        self.progress_dialog.setLabelText(message)
    
    def payment_complete(self, success, message, data):
        self.progress_dialog.close()
        self.pay_btn.setEnabled(True)
        
        if success:
            receipt = data.get('receipt', '')
            self.status_label.setText(f"Payment successful! Receipt: {receipt}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #d1fae5;
                    border: 1px solid #a7f3d0;
                    border-radius: 4px;
                    color: #065f46;
                }
            """)
            
            msg = f"{message}\n\nReceipt Number: {receipt}"
            QMessageBox.information(self, "Payment Success", msg)
            self.accept()
        else:
            self.status_label.setText(f"Payment failed: {message}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #fee2e2;
                    border: 1px solid #fecaca;
                    border-radius: 4px;
                    color: #991b1b;
                }
            """)
            QMessageBox.critical(self, "Payment Failed", message)

class BulkAttendanceDialog(QDialog):
    """Dialog for recording bulk attendance with transaction"""
    def __init__(self, db_handler, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.init_ui()
        self.load_classes_for_attendance()
    
    def init_ui(self):
        self.setWindowTitle("Record Bulk Attendance")
        self.setGeometry(200, 100, 900, 600)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Class/Section selection
        filter_layout = QHBoxLayout()
        
        self.class_combo = QComboBox()
        self.class_combo.addItem("-- Select Class --", None)
        
        self.section_combo = QComboBox()
        self.section_combo.addItem("-- Select Section --", None)
        
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setCalendarPopup(True)
        
        load_btn = QPushButton("Load Students")
        load_btn.clicked.connect(self.load_students_for_attendance)
        load_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #6b7280;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        filter_layout.addWidget(QLabel("Class:"))
        filter_layout.addWidget(self.class_combo)
        filter_layout.addWidget(QLabel("Section:"))
        filter_layout.addWidget(self.section_combo)
        filter_layout.addWidget(QLabel("Date:"))
        filter_layout.addWidget(self.date_edit)
        filter_layout.addWidget(load_btn)
        filter_layout.addStretch()
        
        layout.addLayout(filter_layout)
        
        # Connect class selection
        self.class_combo.currentIndexChanged.connect(self.on_class_selected_attendance)
        
        # Attendance table
        self.attendance_table = QTableWidget()
        self.attendance_table.setColumnCount(4)
        self.attendance_table.setHorizontalHeaderLabels(["Student ID", "Name", "Roll No", "Status"])
        self.attendance_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        layout.addWidget(self.attendance_table)
        
        # Quick action buttons
        action_layout = QHBoxLayout()
        
        mark_all_present = QPushButton("Mark All Present")
        mark_all_present.clicked.connect(lambda: self.mark_all("Present"))
        mark_all_present.setStyleSheet("""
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
        
        mark_all_absent = QPushButton("Mark All Absent")
        mark_all_absent.clicked.connect(lambda: self.mark_all("Absent"))
        mark_all_absent.setStyleSheet("""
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
        
        clear_all = QPushButton("Clear All")
        clear_all.clicked.connect(self.clear_all_attendance)
        clear_all.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #6b7280;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        action_layout.addWidget(mark_all_present)
        action_layout.addWidget(mark_all_absent)
        action_layout.addWidget(clear_all)
        action_layout.addStretch()
        
        layout.addLayout(action_layout)
        
        # Status
        self.status_label = QLabel("Load students to begin...")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #f3f4f6;
                border: 1px solid #d1d5db;
                border-radius: 4px;
                color: #4b5563;
            }
        """)
        layout.addWidget(self.status_label)
        
        # Save button
        button_layout = QHBoxLayout()
        
        self.save_btn = QPushButton("Save Attendance")
        self.save_btn.clicked.connect(self.save_attendance)
        self.save_btn.setEnabled(False)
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
    
    def mark_all(self, status):
        """Mark all students with specified status"""
        for row in range(self.attendance_table.rowCount()):
            combo = self.attendance_table.cellWidget(row, 3)
            if combo:
                combo.setCurrentText(status)
    
    def clear_all_attendance(self):
        """Clear all attendance status to default (Present)"""
        for row in range(self.attendance_table.rowCount()):
            combo = self.attendance_table.cellWidget(row, 3)
            if combo:
                combo.setCurrentText("Present")
    
    def load_classes_for_attendance(self):
        """Load classes for attendance dialog"""
        try:
            self.class_combo.clear()
            self.class_combo.addItem("-- Select Class --", None)
            
            query = "SELECT ClassID, ClassName FROM Class ORDER BY ClassName"
            self.db_handler.cursor.execute(query)
            classes = self.db_handler.cursor.fetchall()
            
            for class_item in classes:
                class_id, class_name = class_item
                self.class_combo.addItem(f"{class_name} ({class_id})", class_id)
            
        except Exception as e:
            print(f"Error loading classes for attendance: {e}")
    
    def on_class_selected_attendance(self, index):
        """When class is selected in attendance dialog"""
        try:
            self.section_combo.clear()
            self.section_combo.addItem("-- Select Section --", None)
            
            class_id = self.class_combo.currentData()
            if not class_id:
                return
            
            query = "SELECT SectionID, SectionName FROM Section WHERE ClassID = ? ORDER BY SectionName"
            self.db_handler.cursor.execute(query, (class_id,))
            sections = self.db_handler.cursor.fetchall()
            
            for section in sections:
                section_id, section_name = section
                self.section_combo.addItem(f"{section_name} ({section_id})", section_id)
            
        except Exception as e:
            print(f"Error loading sections for attendance: {e}")
    
    def load_students_for_attendance(self):
        """Load students for attendance"""
        class_id = self.class_combo.currentData()
        section_id = self.section_combo.currentData()
        
        if not class_id or not section_id:
            QMessageBox.warning(self, "Error", "Please select both class and section!")
            return
        
        try:
            students = self.db_handler.get_students(class_id, section_id)
            self.attendance_table.setRowCount(len(students))
            
            for i, student in enumerate(students):
                # Student ID
                self.attendance_table.setItem(i, 0, QTableWidgetItem(student['StudentID']))
                
                # Name
                self.attendance_table.setItem(i, 1, QTableWidgetItem(student['FullName']))
                
                # Roll No
                self.attendance_table.setItem(i, 2, QTableWidgetItem(str(student.get('RollNumber', ''))))
                
                # Status (ComboBox)
                status_combo = QComboBox()
                status_combo.addItems(["Present", "Absent", "Leave", "Late"])
                status_combo.setCurrentText("Present")
                self.attendance_table.setCellWidget(i, 3, status_combo)
            
            self.save_btn.setEnabled(True)
            self.status_label.setText(f"Loaded {len(students)} students. Ready to record attendance.")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #d1fae5;
                    border: 1px solid #a7f3d0;
                    border-radius: 4px;
                    color: #065f46;
                }
            """)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load students: {str(e)}")
    
    def save_attendance(self):
        """Save attendance records - FIXED VERSION"""
        class_id = self.class_combo.currentData()
        section_id = self.section_combo.currentData()
        date = self.date_edit.date().toString("yyyy-MM-dd")
        
        if not class_id or not section_id:
            QMessageBox.warning(self, "Error", "Please select both class and section!")
            return
        
        # Prepare attendance data in correct format
        attendance_records = []
        for row in range(self.attendance_table.rowCount()):
            student_id_item = self.attendance_table.item(row, 0)
            if not student_id_item:
                continue
                
            student_id = student_id_item.text()
            combo = self.attendance_table.cellWidget(row, 3)
            status = combo.currentText() if combo else "Present"
            
            attendance_records.append({
                'StudentID': student_id,
                'Status': status
            })
        
        # Create attendance data dictionary with CORRECT KEY NAMES
        attendance_data = {
            'class_id': class_id,
            'section_id': section_id,
            'date': date,
            'records': attendance_records,  # CHANGED: Use 'records' key, not JSON string
            'recorded_by': 'Teacher'
        }
        
        print(f"DEBUG: Sending {len(attendance_records)} records with keys: {attendance_data.keys()}")
        print(f"DEBUG: First record: {attendance_records[0] if attendance_records else 'No records'}")
        
        # Show progress dialog
        self.progress_dialog = QProgressDialog("Recording attendance...", "Cancel", 0, 100, self)
        self.progress_dialog.setWindowTitle("Attendance Transaction")
        
        # Create worker thread
        self.worker = TransactionWorker(self.db_handler, 'record_attendance', attendance_data)
        self.worker.progress.connect(self.update_progress)
        self.worker.finished.connect(self.attendance_complete)
        
        # Start transaction
        self.status_label.setText("Recording attendance...")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #fef3c7;
                border: 1px solid #fde68a;
                border-radius: 4px;
                color: #92400e;
            }
        """)
        self.save_btn.setEnabled(False)
        
        self.worker.start()
        self.progress_dialog.show()
        
    def update_progress(self, value, message):
        """Update progress dialog"""
        self.progress_dialog.setValue(value)
        self.progress_dialog.setLabelText(message)
    
    def attendance_complete(self, success, message, data):
        """Handle attendance completion"""
        self.progress_dialog.close()
        self.save_btn.setEnabled(True)
        
        if success:
            self.status_label.setText(f"{message}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #d1fae5;
                    border: 1px solid #a7f3d0;
                    border-radius: 4px;
                    color: #065f46;
                }
            """)
            QMessageBox.information(self, "Success", message)
            self.accept()
        else:
            self.status_label.setText(f"{message}")
            self.status_label.setStyleSheet("""
                QLabel {
                    padding: 10px;
                    background-color: #fee2e2;
                    border: 1px solid #fecaca;
                    border-radius: 4px;
                    color: #991b1b;
                }
            """)
            QMessageBox.critical(self, "Failed", message)