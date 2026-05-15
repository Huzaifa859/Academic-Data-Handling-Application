# teacher_dialog.py
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QDateEdit, QTextEdit,
                             QPushButton, QMessageBox, QFormLayout, 
                             QGroupBox, QTabWidget, QWidget, QSpinBox,
                             QDoubleSpinBox, QCheckBox, QGridLayout)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from datetime import datetime

class TeacherDialog(QDialog):
    """Dialog for adding/editing teachers"""
    def __init__(self, db_handler, teacher_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.teacher_data = teacher_data
        self.is_edit_mode = teacher_data is not None
        self.init_ui()
    
    def init_ui(self):
        title = "Edit Teacher" if self.is_edit_mode else "Add New Teacher"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 700, 650)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Create tab widget
        tabs = QTabWidget()
        
        # Basic Info Tab
        basic_tab = self.create_basic_info_tab()
        tabs.addTab(basic_tab, "Basic Information")
        
        # Professional Info Tab
        professional_tab = self.create_professional_info_tab()
        tabs.addTab(professional_tab, "Professional Information")
        
        # Bank & Salary Tab
        bank_tab = self.create_bank_salary_tab()
        tabs.addTab(bank_tab, "Bank & Salary")
        
        layout.addWidget(tabs)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_teacher)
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
    
    def create_basic_info_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Teacher ID
        self.teacher_id = QLineEdit()
        self.teacher_id.setPlaceholderText("Auto-generated if new")
        layout.addRow("Teacher ID:", self.teacher_id)
        
        # Name
        name_layout = QHBoxLayout()
        self.first_name = QLineEdit()
        self.first_name.setPlaceholderText("First Name")
        self.last_name = QLineEdit()
        self.last_name.setPlaceholderText("Last Name")
        name_layout.addWidget(self.first_name)
        name_layout.addWidget(self.last_name)
        layout.addRow("Name:", name_layout)
        
        # CNIC
        self.cnic = QLineEdit()
        self.cnic.setPlaceholderText("12345-1234567-1")
        layout.addRow("CNIC:", self.cnic)
        
        # Date of Birth
        self.dob = QDateEdit()
        self.dob.setDate(QDate.currentDate().addYears(-30))
        self.dob.setCalendarPopup(True)
        layout.addRow("Date of Birth:", self.dob)
        
        # Gender
        self.gender = QComboBox()
        self.gender.addItems(["Male", "Female"])
        layout.addRow("Gender:", self.gender)
        
        # Blood Group
        self.blood_group = QComboBox()
        self.blood_group.addItems(["", "O+", "O-", "A+", "A-", "B+", "B-", "AB+", "AB-"])
        layout.addRow("Blood Group:", self.blood_group)
        
        # Contact Info Group
        contact_group = QGroupBox("Contact Information")
        contact_layout = QFormLayout(contact_group)
        
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("0300-1234567")
        contact_layout.addRow("Phone:", self.phone)
        
        self.alternate_phone = QLineEdit()
        self.alternate_phone.setPlaceholderText("Alternate Phone")
        contact_layout.addRow("Alternate Phone:", self.alternate_phone)
        
        self.email = QLineEdit()
        self.email.setPlaceholderText("teacher@school.edu.pk")
        contact_layout.addRow("Email:", self.email)
        
        self.address = QTextEdit()
        self.address.setMaximumHeight(60)
        self.address.setPlaceholderText("Residential Address")
        contact_layout.addRow("Address:", self.address)
        
        self.city = QLineEdit()
        self.city.setPlaceholderText("City")
        contact_layout.addRow("City:", self.city)
        
        self.province = QLineEdit()
        self.province.setPlaceholderText("Province")
        contact_layout.addRow("Province:", self.province)
        
        layout.addRow(contact_group)
        
        # Emergency Contact
        emergency_group = QGroupBox("Emergency Contact")
        emergency_layout = QFormLayout(emergency_group)
        
        self.emergency_contact = QLineEdit()
        self.emergency_contact.setPlaceholderText("Emergency Contact Number")
        emergency_layout.addRow("Contact Number:", self.emergency_contact)
        
        layout.addRow(emergency_group)
        
        return widget
    
    def create_professional_info_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Qualification
        self.qualification = QLineEdit()
        self.qualification.setPlaceholderText("e.g., M.Sc. Physics, B.Ed.")
        layout.addRow("Qualification:", self.qualification)
        
        # Specialization
        self.specialization = QLineEdit()
        self.specialization.setPlaceholderText("e.g., Physics, Mathematics")
        layout.addRow("Specialization:", self.specialization)
        
        # Designation
        self.designation = QComboBox()
        self.designation.addItems(["Teacher", "Senior Teacher", "Head of Department", 
                                  "Vice Principal", "Principal", "Coordinator"])
        layout.addRow("Designation:", self.designation)
        
        # Joining Date
        self.joining_date = QDateEdit()
        self.joining_date.setDate(QDate.currentDate())
        self.joining_date.setCalendarPopup(True)
        layout.addRow("Joining Date:", self.joining_date)
        
        # Experience
        self.experience_years = QSpinBox()
        self.experience_years.setRange(0, 50)
        self.experience_years.setValue(5)
        layout.addRow("Experience (Years):", self.experience_years)
        
        # Status
        self.status = QComboBox()
        self.status.addItems(["Active", "Inactive", "Resigned", "Retired"])
        layout.addRow("Status:", self.status)
        
        return widget
    
    def create_bank_salary_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Bank Details Group
        bank_group = QGroupBox("Bank Account Details")
        bank_layout = QFormLayout(bank_group)
        
        self.bank_name = QLineEdit()
        self.bank_name.setPlaceholderText("Bank Name")
        bank_layout.addRow("Bank Name:", self.bank_name)
        
        self.account_number = QLineEdit()
        self.account_number.setPlaceholderText("Account Number")
        bank_layout.addRow("Account Number:", self.account_number)
        
        layout.addRow(bank_group)
        
        # Salary Details Group
        salary_group = QGroupBox("Salary Information")
        salary_layout = QFormLayout(salary_group)
        
        self.salary = QDoubleSpinBox()
        self.salary.setRange(0, 1000000)
        self.salary.setValue(50000)
        self.salary.setPrefix("PKR ")
        self.salary.setDecimals(2)
        salary_layout.addRow("Monthly Salary:", self.salary)
        
        layout.addRow(salary_group)
        
        return widget
    
    def load_existing_data(self):
        """Load existing teacher data"""
        if not self.teacher_data:
            return
        
        try:
            # Basic info
            self.teacher_id.setText(self.teacher_data[0])
            names = self.teacher_data[3].split() if self.teacher_data[3] else ["", ""]
            self.first_name.setText(names[0] if len(names) > 0 else "")
            self.last_name.setText(names[1] if len(names) > 1 else "")
            
            self.cnic.setText(self.teacher_data[3] if self.teacher_data[3] else "")
            
            if self.teacher_data[4]:  # DOB
                self.dob.setDate(QDate.fromString(str(self.teacher_data[4]), "yyyy-MM-dd"))
            
            self.gender.setCurrentText(self.teacher_data[5] if self.teacher_data[5] else "Male")
            self.blood_group.setCurrentText(self.teacher_data[19] if len(self.teacher_data) > 19 else "")
            
            self.phone.setText(self.teacher_data[10] if self.teacher_data[10] else "")
            self.alternate_phone.setText(self.teacher_data[11] if self.teacher_data[11] else "")
            self.email.setText(self.teacher_data[12] if self.teacher_data[12] else "")
            self.address.setText(self.teacher_data[14] if self.teacher_data[14] else "")
            self.city.setText(self.teacher_data[15] if self.teacher_data[15] else "")
            self.province.setText(self.teacher_data[16] if self.teacher_data[16] else "")
            self.emergency_contact.setText(self.teacher_data[13] if self.teacher_data[13] else "")
            
            # Professional info
            self.qualification.setText(self.teacher_data[6] if self.teacher_data[6] else "")
            self.specialization.setText(self.teacher_data[7] if self.teacher_data[7] else "")
            self.designation.setCurrentText(self.teacher_data[8] if self.teacher_data[8] else "Teacher")
            
            if self.teacher_data[9]:  # Joining date
                self.joining_date.setDate(QDate.fromString(str(self.teacher_data[9]), "yyyy-MM-dd"))
            
            self.experience_years.setValue(self.teacher_data[10] if self.teacher_data[10] else 0)
            self.status.setCurrentText(self.teacher_data[21] if len(self.teacher_data) > 21 else "Active")
            
            # Bank & Salary
            self.bank_name.setText(self.teacher_data[22] if len(self.teacher_data) > 22 else "")
            self.account_number.setText(self.teacher_data[21] if len(self.teacher_data) > 21 else "")
            
            if len(self.teacher_data) > 23 and self.teacher_data[23]:
                self.salary.setValue(float(self.teacher_data[23]))
            
        except Exception as e:
            print(f"Error loading teacher data: {e}")
    
    def save_teacher(self):
        """Save teacher data"""
        # Validate required fields
        if not self.first_name.text() or not self.last_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter teacher name!")
            return
        
        if not self.cnic.text():
            QMessageBox.warning(self, "Validation Error", "Please enter CNIC!")
            return
        
        if not self.qualification.text():
            QMessageBox.warning(self, "Validation Error", "Please enter qualification!")
            return
        
        if not self.specialization.text():
            QMessageBox.warning(self, "Validation Error", "Please enter specialization!")
            return
        
        if not self.phone.text():
            QMessageBox.warning(self, "Validation Error", "Please enter phone number!")
            return
        
        if not self.email.text():
            QMessageBox.warning(self, "Validation Error", "Please enter email!")
            return
        
        try:
            # Generate or get teacher ID
            teacher_id = self.teacher_id.text()
            if not teacher_id and not self.is_edit_mode:
                # Generate new ID
                year = datetime.now().year % 100
                self.db_handler.cursor.execute("SELECT MAX(TeacherID) FROM Teacher")
                max_id = self.db_handler.cursor.fetchone()[0]
                if max_id and max_id.startswith("T"):
                    num = int(max_id[1:]) + 1
                else:
                    num = 1
                teacher_id = f"T{num:03d}"
            
            # Save teacher data
            if self.is_edit_mode:
                self.update_teacher(teacher_id)
            else:
                self.add_new_teacher(teacher_id)
            
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save teacher: {str(e)}")
    
    def update_teacher(self, teacher_id):
        """Update existing teacher"""
        query = """
            UPDATE Teacher SET
                FirstName = ?, LastName = ?, CNIC = ?, DateOfBirth = ?, Gender = ?,
                Qualification = ?, Specialization = ?, Designation = ?, JoiningDate = ?,
                ExperienceYears = ?, Phone = ?, AlternatePhone = ?, Email = ?,
                EmergencyContact = ?, Address = ?, City = ?, Province = ?,
                BloodGroup = ?, BankAccountNumber = ?, BankName = ?, Salary = ?,
                Status = ?
            WHERE TeacherID = ?
        """
        
        params = (
            self.first_name.text(),
            self.last_name.text(),
            self.cnic.text(),
            self.dob.date().toString("yyyy-MM-dd"),
            self.gender.currentText(),
            self.qualification.text(),
            self.specialization.text(),
            self.designation.currentText(),
            self.joining_date.date().toString("yyyy-MM-dd"),
            self.experience_years.value(),
            self.phone.text(),
            self.alternate_phone.text(),
            self.email.text(),
            self.emergency_contact.text(),
            self.address.toPlainText(),
            self.city.text(),
            self.province.text(),
            self.blood_group.currentText(),
            self.account_number.text(),
            self.bank_name.text(),
            float(self.salary.value()),
            self.status.currentText(),
            teacher_id
        )
        
        self.db_handler.cursor.execute(query, params)
        self.db_handler.connection.commit()
        
        QMessageBox.information(self, "Success", "Teacher updated successfully!")
    
    def add_new_teacher(self, teacher_id):
        """Add new teacher"""
        query = """
            INSERT INTO Teacher (
                TeacherID, FirstName, LastName, CNIC, DateOfBirth, Gender,
                Qualification, Specialization, Designation, JoiningDate,
                ExperienceYears, Phone, AlternatePhone, Email, EmergencyContact,
                Address, City, Province, BloodGroup, BankAccountNumber, BankName,
                Salary, Status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        params = (
            teacher_id,
            self.first_name.text(),
            self.last_name.text(),
            self.cnic.text(),
            self.dob.date().toString("yyyy-MM-dd"),
            self.gender.currentText(),
            self.qualification.text(),
            self.specialization.text(),
            self.designation.currentText(),
            self.joining_date.date().toString("yyyy-MM-dd"),
            self.experience_years.value(),
            self.phone.text(),
            self.alternate_phone.text(),
            self.email.text(),
            self.emergency_contact.text(),
            self.address.toPlainText(),
            self.city.text(),
            self.province.text(),
            self.blood_group.currentText(),
            self.account_number.text(),
            self.bank_name.text(),
            float(self.salary.value()),
            self.status.currentText()
        )
        
        self.db_handler.cursor.execute(query, params)
        self.db_handler.connection.commit()
        
        QMessageBox.information(self, "Success", f"Teacher {teacher_id} added successfully!")